"""
Data Manager - Handles data storage and retrieval
Uses JSON file storage (free!) - no database required
Can be upgraded to PostgreSQL/Supabase later
"""

import json
import os
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from pathlib import Path

from src.models.company import Company, CompanyCategory


class DataManager:
    """Manages company data using JSON file storage"""
    
    def __init__(self, data_file: str = None):
        """
        Initialize data manager
        
        Args:
            data_file: Path to JSON data file (default: src/data/companies.json)
        """
        if data_file is None:
            data_file = os.getenv("JSON_DATA_PATH", "src/data/companies.json")
        
        self.data_file = Path(data_file)
        self.companies: Dict[str, Company] = {}
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """Create data directory if it doesn't exist"""
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not self.data_file.exists():
            # Create empty data file
            with open(self.data_file, 'w') as f:
                json.dump([], f)
    
    async def initialize(self):
        """Load data from JSON file"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Convert to Company objects
            self.companies = {}
            for item in data:
                try:
                    company = Company(**item)
                    self.companies[company.id] = company
                except Exception as e:
                    print(f"Warning: Failed to load company: {e}")
                    continue
            
            print(f"✅ Loaded {len(self.companies)} companies from {self.data_file}")
        
        except json.JSONDecodeError:
            print(f"⚠️  Invalid JSON in {self.data_file}, starting with empty dataset")
            self.companies = {}
        except FileNotFoundError:
            print(f"⚠️  Data file not found at {self.data_file}, starting with empty dataset")
            self.companies = {}
    
    async def save(self):
        """Save data to JSON file"""
        data = [company.model_dump(mode='json') for company in self.companies.values()]
        
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        
        print(f"💾 Saved {len(data)} companies to {self.data_file}")
    
    async def close(self):
        """Save and cleanup"""
        await self.save()
    
    # ==========================================
    # CRUD Operations
    # ==========================================
    
    async def add(self, company: Company) -> Company:
        """Add a new company"""
        self.companies[company.id] = company
        await self.save()
        return company
    
    async def update(self, company: Company) -> Company:
        """Update an existing company"""
        company.last_updated = datetime.utcnow()
        self.companies[company.id] = company
        await self.save()
        return company
    
    async def delete(self, company_id: str) -> bool:
        """Delete a company"""
        if company_id in self.companies:
            del self.companies[company_id]
            await self.save()
            return True
        return False
    
    async def get_by_id(self, company_id: str) -> Optional[Company]:
        """Get company by ID"""
        return self.companies.get(company_id)
    
    async def get_by_slug(self, slug: str) -> Optional[Company]:
        """Get company by slug"""
        for company in self.companies.values():
            if company.slug == slug:
                return company
        return None
    
    async def count(self) -> int:
        """Get total number of companies"""
        return len(self.companies)
    
    # ==========================================
    # Search & Filter
    # ==========================================
    
    async def search(
        self,
        filters: Dict[str, Any],
        limit: int = 10,
        offset: int = 0
    ) -> List[Company]:
        """
        Search companies with filters
        
        Supported filters:
        - q: search term (searches name, description, tags)
        - category: CompanyCategory enum
        - min_funding: minimum funding in USD
        - founded_after: year
        - min_visibility_score: minimum score
        """
        results = list(self.companies.values())
        
        # Apply filters
        if "q" in filters and filters["q"]:
            query = filters["q"].lower()
            results = [
                c for c in results
                if query in c.name.lower()
                or (c.description and query in c.description.lower())
                or any(query in tag.lower() for tag in c.tags)
            ]
        
        if "category" in filters:
            category = filters["category"]
            results = [c for c in results if category in c.categories]
        
        if "min_funding" in filters and filters["min_funding"]:
            min_funding = filters["min_funding"]
            results = [
                c for c in results
                if c.funding and c.funding.total_raised_usd
                and c.funding.total_raised_usd >= min_funding
            ]
        
        if "founded_after" in filters and filters["founded_after"]:
            year = filters["founded_after"]
            results = [
                c for c in results
                if c.founded_year and c.founded_year >= year
            ]
        
        if "min_visibility_score" in filters and filters["min_visibility_score"]:
            min_score = filters["min_visibility_score"]
            results = [
                c for c in results
                if c.visibility_score and c.visibility_score.overall >= min_score
            ]
        
        # Sort by relevance (visibility score, then name)
        results.sort(
            key=lambda c: (
                -(c.visibility_score.overall if c.visibility_score else 0),
                c.name.lower()
            )
        )
        
        # Apply pagination
        return results[offset:offset + limit]
    
    async def count_filtered(self, filters: Dict[str, Any]) -> int:
        """Count companies matching filters"""
        results = await self.search(filters, limit=999999, offset=0)
        return len(results)
    
    async def filter_by_category(
        self,
        category: CompanyCategory,
        limit: int = 20
    ) -> List[Company]:
        """Get companies by category"""
        results = [
            c for c in self.companies.values()
            if category in c.categories
        ]
        
        # Sort by visibility score
        results.sort(
            key=lambda c: -(c.visibility_score.overall if c.visibility_score else 0)
        )
        
        return results[:limit]
    
    async def get_trending(self, days: int = 7, limit: int = 10) -> List[Company]:
        """
        Get trending companies (recently updated with high visibility)
        """
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        results = [
            c for c in self.companies.values()
            if c.last_updated >= cutoff_date
        ]
        
        # Sort by combination of recency and visibility
        results.sort(
            key=lambda c: (
                c.last_updated,
                -(c.visibility_score.overall if c.visibility_score else 0)
            ),
            reverse=True
        )
        
        return results[:limit]
    
    async def get_recent(self, limit: int = 20) -> List[Company]:
        """Get recently added companies"""
        results = list(self.companies.values())
        results.sort(key=lambda c: c.first_seen, reverse=True)
        return results[:limit]
    
    async def get_category_distribution(self) -> Dict[str, int]:
        """Get count of companies per category"""
        distribution = {}
        
        for company in self.companies.values():
            for category in company.categories:
                cat_name = category.value if hasattr(category, 'value') else str(category)
                distribution[cat_name] = distribution.get(cat_name, 0) + 1
        
        # Sort by count
        return dict(sorted(distribution.items(), key=lambda x: x[1], reverse=True))
    
    # ==========================================
    # Bulk Operations
    # ==========================================
    
    async def add_many(self, companies: List[Company]) -> int:
        """Add multiple companies"""
        added = 0
        for company in companies:
            if company.id not in self.companies:
                self.companies[company.id] = company
                added += 1
        
        await self.save()
        return added
    
    async def update_many(self, companies: List[Company]) -> int:
        """Update multiple companies"""
        updated = 0
        for company in companies:
            if company.id in self.companies:
                company.last_updated = datetime.utcnow()
                self.companies[company.id] = company
                updated += 1
        
        await self.save()
        return updated
    
    async def get_all(self) -> List[Company]:
        """Get all companies"""
        return list(self.companies.values())
    
    # ==========================================
    # Deduplication
    # ==========================================
    
    async def find_duplicates(self) -> List[List[Company]]:
        """Find potential duplicate companies (same name or website)"""
        duplicates = []
        seen_names = {}
        seen_websites = {}
        
        for company in self.companies.values():
            # Check name duplicates
            name_key = company.name.lower().strip()
            if name_key in seen_names:
                duplicates.append([seen_names[name_key], company])
            else:
                seen_names[name_key] = company
            
            # Check website duplicates
            if company.website:
                website_key = str(company.website).lower()
                if website_key in seen_websites:
                    duplicates.append([seen_websites[website_key], company])
                else:
                    seen_websites[website_key] = company
        
        return duplicates
