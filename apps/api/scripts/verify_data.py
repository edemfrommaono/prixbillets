
import os
import sys

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from sqlmodel import Session, create_engine, select, func
from packages.config.settings import settings
from packages.shared_types.models import Country, Source

DATABASE_URL = os.getenv("DATABASE_URL", settings.DATABASE_URL)
engine = create_engine(DATABASE_URL)

def verify():
    with Session(engine) as session:
        # Count countries
        country_count = session.exec(select(func.count(Country.id))).one()
        print(f"Total Countries: {country_count}")
        
        # Count sources
        source_count = session.exec(select(func.count(Source.id))).one()
        print(f"Total Sources: {source_count}")
        
        # List countries
        countries = session.exec(select(Country)).all()
        print("\nCountries List:")
        for c in countries:
            print(f"- {c.name} ({c.code})")

if __name__ == "__main__":
    verify()
