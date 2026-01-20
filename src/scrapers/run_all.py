"""
Run All Scrapers
Orchestrates all data source scrapers and updates the database
"""

import asyncio
import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.scrapers.producthunt_scraper import ProductHuntScraper
# Import other scrapers as you create them
# from src.scrapers.futurepedia_scraper import FuturepediaScraper
# from src.scrapers.theresanaiforthat_scraper import TheresAnAIForThatScraper

from src.utils.data_manager import DataManager
from src.utils.visibility_scorer import score_companies


async def run_all_scrapers():
    """Run all enabled scrapers and update database"""
    
    print("=" * 60)
    print("🤖 AI Company Directory - Data Scraper")
    print("=" * 60)
    print(f"Started: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC\n")
    
    # Initialize data manager
    data_manager = DataManager()
    await data_manager.initialize()
    
    initial_count = await data_manager.count()
    print(f"📊 Current database: {initial_count} companies\n")
    
    all_new_companies = []
    
    # ==========================================
    # Run ProductHunt Scraper
    # ==========================================
    print("🔍 Running ProductHunt scraper...")
    try:
        ph_scraper = ProductHuntScraper(delay_min=2, delay_max=4)
        ph_companies = ph_scraper.scrape_ai_products(limit=50)
        
        print(f"  ✅ ProductHunt: Found {len(ph_companies)} companies")
        all_new_companies.extend(ph_companies)
    
    except Exception as e:
        print(f"  ❌ ProductHunt scraper failed: {e}")
    
    # ==========================================
    # Run Futurepedia Scraper (TODO)
    # ==========================================
    # print("\n🔍 Running Futurepedia scraper...")
    # try:
    #     fp_scraper = FuturepediaScraper()
    #     fp_companies = fp_scraper.scrape()
    #     all_new_companies.extend(fp_companies)
    # except Exception as e:
    #     print(f"  ❌ Futurepedia scraper failed: {e}")
    
    # ==========================================
    # Run There's An AI For That Scraper (TODO)
    # ==========================================
    # print("\n🔍 Running There's An AI For That scraper...")
    # ...
    
    # ==========================================
    # Process Scraped Data
    # ==========================================
    print(f"\n📊 Total scraped: {len(all_new_companies)} companies")
    
    if not all_new_companies:
        print("⚠️  No new companies scraped")
        return
    
    # Remove duplicates (by name)
    unique_companies = {}
    for company in all_new_companies:
        key = company.name.lower().strip()
        if key not in unique_companies:
            unique_companies[key] = company
        else:
            # Merge data from multiple sources
            existing = unique_companies[key]
            # Add sources
            for source in company.sources:
                if source not in existing.sources:
                    existing.sources.append(source)
            # Add categories
            for cat in company.categories:
                if cat not in existing.categories:
                    existing.categories.append(cat)
    
    unique_companies_list = list(unique_companies.values())
    print(f"✅ Unique companies: {len(unique_companies_list)}")
    
    # ==========================================
    # Calculate Visibility Scores
    # ==========================================
    print("\n🎯 Calculating AI Visibility Scores...")
    scored_companies = await score_companies(unique_companies_list)
    
    # ==========================================
    # Update Database
    # ==========================================
    print("\n💾 Updating database...")
    
    new_added = 0
    updated = 0
    
    for company in scored_companies:
        existing = await data_manager.get_by_id(company.id)
        
        if not existing:
            # New company
            await data_manager.add(company)
            new_added += 1
            print(f"  ➕ Added: {company.name} (Score: {company.visibility_score.overall if company.visibility_score else 'N/A'})")
        else:
            # Update existing company
            # Merge data
            existing.last_updated = datetime.utcnow()
            
            # Update description if new one is longer
            if company.description and (not existing.description or len(company.description) > len(existing.description)):
                existing.description = company.description
            
            # Merge categories
            for cat in company.categories:
                if cat not in existing.categories:
                    existing.categories.append(cat)
            
            # Merge sources
            for source in company.sources:
                source_exists = any(s.name == source.name for s in existing.sources)
                if not source_exists:
                    existing.sources.append(source)
            
            # Update visibility score if calculated
            if company.visibility_score:
                existing.visibility_score = company.visibility_score
            
            await data_manager.update(existing)
            updated += 1
    
    # ==========================================
    # Final Statistics
    # ==========================================
    final_count = await data_manager.count()
    
    print("\n" + "=" * 60)
    print("📊 Scraper Run Summary")
    print("=" * 60)
    print(f"Initial companies:  {initial_count}")
    print(f"New companies:      {new_added}")
    print(f"Updated companies:  {updated}")
    print(f"Final companies:    {final_count}")
    print(f"Net change:         +{final_count - initial_count}")
    print("=" * 60)
    print(f"Completed: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print("✅ All scrapers completed successfully!\n")
    
    await data_manager.close()


if __name__ == "__main__":
    asyncio.run(run_all_scrapers())
