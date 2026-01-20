"""
ProductHunt Scraper
Scrapes AI companies/products from ProductHunt
FREE - No API key required for public data
"""

import requests
from bs4 import BeautifulSoup
import time
import random
from datetime import datetime
from typing import List, Optional
from urllib.parse import urljoin

from src.models.company import Company, Product, CompanyCategory, DataSource


class ProductHuntScraper:
    """Scrape AI products from ProductHunt"""
    
    BASE_URL = "https://www.producthunt.com"
    
    def __init__(self, delay_min=2, delay_max=5):
        """
        Initialize scraper
        
        Args:
            delay_min: Minimum delay between requests (seconds)
            delay_max: Maximum delay between requests (seconds)
        """
        self.delay_min = delay_min
        self.delay_max = delay_max
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def _delay(self):
        """Random delay between requests to be respectful"""
        time.sleep(random.uniform(self.delay_min, self.delay_max))
    
    def scrape_ai_products(self, limit=50) -> List[Company]:
        """
        Scrape AI products from ProductHunt
        
        Args:
            limit: Maximum number of products to scrape
            
        Returns:
            List of Company objects
        """
        companies = []
        
        # Search for AI-related products
        search_terms = [
            "AI assistant",
            "ChatGPT",
            "machine learning",
            "artificial intelligence",
            "LLM",
            "generative AI"
        ]
        
        for term in search_terms:
            print(f"🔍 Searching ProductHunt for: {term}")
            
            try:
                # Note: This is a simplified scraper
                # For production, you'd want to use ProductHunt's API
                # or a more sophisticated scraping approach
                
                url = f"{self.BASE_URL}/search?q={term.replace(' ', '+')}"
                
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find product cards (structure may vary)
                # This is a placeholder - actual scraping logic depends on page structure
                product_cards = soup.find_all('div', {'data-test': 'product-card'})[:5]
                
                for card in product_cards:
                    try:
                        company = self._parse_product_card(card)
                        if company and company.id not in [c.id for c in companies]:
                            companies.append(company)
                            print(f"  ✅ Found: {company.name}")
                            
                            if len(companies) >= limit:
                                return companies
                    
                    except Exception as e:
                        print(f"  ⚠️  Error parsing card: {e}")
                        continue
                
                self._delay()
            
            except Exception as e:
                print(f"  ❌ Error scraping '{term}': {e}")
                continue
        
        return companies
    
    def _parse_product_card(self, card) -> Optional[Company]:
        """
        Parse a ProductHunt product card into a Company object
        
        This is a template - actual parsing depends on HTML structure
        """
        try:
            # Extract basic info (placeholder logic)
            name_elem = card.find('h3')
            if not name_elem:
                return None
            
            name = name_elem.text.strip()
            
            # Create company ID (slug)
            company_id = f"comp_ph_{name.lower().replace(' ', '_').replace('.', '')[:20]}"
            
            # Extract description
            desc_elem = card.find('p')
            description = desc_elem.text.strip() if desc_elem else None
            
            # Extract link
            link_elem = card.find('a')
            website = link_elem.get('href') if link_elem else None
            if website and not website.startswith('http'):
                website = urljoin(self.BASE_URL, website)
            
            # Determine categories (basic keyword matching)
            categories = self._determine_categories(name, description)
            
            # Create data source reference
            source = DataSource(
                name="ProductHunt",
                url=website,
                last_scraped=datetime.utcnow(),
                data_points=["name", "description", "website", "categories"]
            )
            
            # Create company object
            company = Company(
                id=company_id,
                name=name,
                slug=name.lower().replace(' ', '-').replace('.', ''),
                description=description,
                website=website,
                categories=categories,
                sources=[source],
                first_seen=datetime.utcnow(),
                last_updated=datetime.utcnow(),
                data_quality_score=40  # Low score for minimal data
            )
            
            return company
        
        except Exception as e:
            print(f"Error parsing card: {e}")
            return None
    
    def _determine_categories(self, name: str, description: Optional[str]) -> List[CompanyCategory]:
        """
        Determine company categories based on name and description
        Uses simple keyword matching
        """
        categories = []
        text = f"{name} {description or ''}".lower()
        
        # Keyword mapping
        category_keywords = {
            CompanyCategory.LLM: ['llm', 'language model', 'gpt', 'chatbot', 'conversational'],
            CompanyCategory.CHATBOT: ['chatbot', 'chat', 'assistant', 'conversational'],
            CompanyCategory.IMAGE_GENERATION: ['image', 'photo', 'picture', 'art', 'dall-e', 'midjourney'],
            CompanyCategory.VIDEO_GENERATION: ['video', 'film', 'movie'],
            CompanyCategory.CODE_ASSISTANT: ['code', 'developer', 'programming', 'copilot'],
            CompanyCategory.PRODUCTIVITY: ['productivity', 'workflow', 'automation', 'task'],
            CompanyCategory.MARKETING: ['marketing', 'seo', 'content'],
            CompanyCategory.CUSTOMER_SUPPORT: ['support', 'customer', 'helpdesk'],
        }
        
        for category, keywords in category_keywords.items():
            if any(keyword in text for keyword in keywords):
                categories.append(category)
        
        # Default category if none found
        if not categories:
            categories.append(CompanyCategory.OTHER)
        
        return categories


# ==========================================
# CLI for testing
# ==========================================

if __name__ == "__main__":
    print("🚀 ProductHunt AI Products Scraper")
    print("=" * 50)
    
    scraper = ProductHuntScraper()
    companies = scraper.scrape_ai_products(limit=10)
    
    print(f"\n✅ Scraped {len(companies)} companies from ProductHunt")
    
    for i, company in enumerate(companies, 1):
        print(f"\n{i}. {company.name}")
        print(f"   Categories: {', '.join([c.value for c in company.categories])}")
        print(f"   Website: {company.website}")
        print(f"   Description: {company.description[:100]}..." if company.description else "   No description")
    
    # Save to JSON
    import json
    from pathlib import Path
    
    output_file = Path("src/data/producthunt_scraped.json")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    data = [company.model_dump(mode='json') for company in companies]
    
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"\n💾 Saved to {output_file}")
