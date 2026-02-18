
import os
import sys
from datetime import datetime

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from sqlmodel import Session, create_engine, select
from sqlalchemy.dialects.postgresql import insert
from packages.config.settings import settings
from packages.shared_types.models import Country, Source, CountryStatus, SourceType, ItemCategory

# Get DB URL from env or settings (with fallback)
DATABASE_URL = os.getenv("DATABASE_URL", settings.DATABASE_URL)

engine = create_engine(DATABASE_URL, echo=True)

COUNTRIES = [
    {"name": "Togo", "code": "TG", "status": CountryStatus.RUMOR},
    {"name": "Bénin", "code": "BJ", "status": CountryStatus.RUMOR},
    {"name": "Ghana", "code": "GH", "status": CountryStatus.RUMOR},
    {"name": "Côte d’Ivoire", "code": "CI", "status": CountryStatus.RUMOR},
    {"name": "Nigeria", "code": "NG", "status": CountryStatus.RUMOR},
    {"name": "Sénégal", "code": "SN", "status": CountryStatus.RUMOR},
    {"name": "Burkina Faso", "code": "BF", "status": CountryStatus.RUMOR},
    {"name": "Mali", "code": "ML", "status": CountryStatus.RUMOR},
    {"name": "Guinée", "code": "GN", "status": CountryStatus.RUMOR},
    {"name": "Niger", "code": "NE", "status": CountryStatus.RUMOR},
    {"name": "Sierra Leone", "code": "SL", "status": CountryStatus.RUMOR},
    {"name": "Liberia", "code": "LR", "status": CountryStatus.RUMOR},
    {"name": "Gambie", "code": "GM", "status": CountryStatus.RUMOR},
    {"name": "Cap-Vert", "code": "CV", "status": CountryStatus.RUMOR},
    {"name": "Guinée-Bissau", "code": "GW", "status": CountryStatus.RUMOR},
]

# JSON structure for official aviation sources (placeholder structure)
SOURCE_TEMPLATE = {
    "official_site": "",
    "twitter": "",
    "facebook": "",
    "press_center": ""
}

def seed_countries(session: Session):
    print("Seeding countries...")
    for country_data in COUNTRIES:
        # Check if exists
        statement = select(Country).where(Country.code == country_data["code"])
        existing = session.exec(statement).first()
        
        if not existing:
            country = Country(**country_data)
            session.add(country)
            session.commit()
            session.refresh(country)
            print(f"Created country: {country.name}")
            
            # Create official source placeholder for this country
            seed_official_source(session, country)
        else:
            print(f"Country exists: {existing.name}")

def seed_official_source(session: Session, country: Country):
    source_name = f"Official Source - {country.name}"
    statement = select(Source).where(Source.name == source_name)
    existing = session.exec(statement).first()
    
    if not existing:
        source = Source(
            name=source_name,
            source_type=SourceType.GOVERNMENT,
            base_trust_score=50,
            country_id=country.id,
            meta=SOURCE_TEMPLATE
        )
        session.add(source)
        session.commit()
        print(f"Created source for {country.name}")

def main():
    with Session(engine) as session:
        seed_countries(session)

if __name__ == "__main__":
    main()
