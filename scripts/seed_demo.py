"""Run from project root with python -m scripts.seed_demo."""
from datetime import date, timedelta

from sqlalchemy.orm import Session

from app.models import Base, engine
from app.routes.ingest import Batch, JobInput, import_batch

ROWS = [
    ("Clinical Data Engineer", "Bowery Signal", "Full-time", "Hybrid", "Manhattan", "$95k–120k", 5, "Build quality checks for longitudinal health records."),
    ("Genomics Research Associate", "Astoria Sequence", "Research", "Onsite", "Queens", "$72k–90k", 5, "Compare RNA sequencing results across research cohorts."),
    ("Bioinformatics Intern", "Canal Atlas", "Summer Internship", "Hybrid", "SoHo", "$32/hour", 4, "Develop reproducible notebooks for gene expression analysis."),
    ("Health Data Fellow", "Harbor Metrics", "Fellowship", "Remote", "NYC", "$60k stipend", 4, "Study how care access varies across neighborhoods."),
    ("Research Programmer", "Prospect Array", "Research", "Hybrid", "Brooklyn", "$82k–98k", 5, "Build analysis tools for a computational biology team."),
    ("Clinical Analytics Intern", "Mott Health Lab", "Internship", "Onsite", "Bronx", "$29/hour", 3, "Explore synthetic clinical datasets and summarize trends."),
    ("Computational Biologist", "Hudson Helix", "Full-Time", "Hybrid", "West Harlem", "$110k–135k", 5, "Model cellular pathways using multi-omics data."),
    ("Biomedical Data Analyst", "East River Informatics", "Full-Time", "Hybrid", "Long Island City", "$85k–105k", 4, "Turn clinical data into interpretable reports for research teams."),
]


def seed():
    jobs = []
    for i, (position, company, role, model, area, salary, fit, summary) in enumerate(ROWS):
        jobs.append(JobInput(position=position, company=company, role_type_raw=role, work_model=model,
            location=f"{area}, NY", salary_range=salary, career_relevance=fit, industry="HealthTech",
            summary=summary, qualification_match="Strong Fit" if fit>=4 else "Partial Fit",
            job_url=f"https://example.org/demo/{i+1}", apply_by_date=date.today()+timedelta(days=24-i*3)))
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        print(import_batch(db, Batch(source="Demo data", jobs=jobs)))


if __name__ == "__main__":
    seed()
