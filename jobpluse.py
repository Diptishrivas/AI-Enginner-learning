import pandas as pd
from collections import Counter

# ==========================================
# JOBPULSE - JOB MARKET ANALYZER
# ==========================================

# Sample job data
jobs = [
    {
        "job_title": "Data Engineer",
        "company": "Amazon",
        "location": "Bangalore",
        "salary": 1200000,
        "skills": "Python, SQL, AWS, Spark"
    },
    {
        "job_title": "Data Analyst",
        "company": "Google",
        "location": "Bangalore",
        "salary": 900000,
        "skills": "Python, SQL, Excel, PowerBI"
    },
    {
        "job_title": "Backend Developer",
        "company": "Microsoft",
        "location": "Hyderabad",
        "salary": 1100000,
        "skills": "Python, FastAPI, SQL, AWS"
    },
    {
        "job_title": "Data Engineer",
        "company": "Infosys",
        "location": "Pune",
        "salary": 800000,
        "skills": "Python, SQL, Airflow, AWS"
    },
    {
        "job_title": "ML Engineer",
        "company": "Adobe",
        "location": "Noida",
        "salary": 1400000,
        "skills": "Python, Machine Learning, SQL, AWS"
    },
    {
        "job_title": "Data Engineer",
        "company": "TCS",
        "location": "Indore",
        "salary": 700000,
        "skills": "Python, SQL, Spark, Airflow"
    }
]


# ==========================================
# EXTRACT
# ==========================================

def extract_data():
    print("\nExtracting job data...")

    df = pd.DataFrame(jobs)

    print("Data extracted successfully!")

    return df


# ==========================================
# TRANSFORM
# ==========================================

def transform_data(df):

    print("\nTransforming data...")

    # Remove duplicate jobs
    df = df.drop_duplicates()

    # Clean column names
    df.columns = df.columns.str.lower().str.strip()

    # Convert salary to numeric
    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce"
    )

    # Remove missing values
    df = df.dropna(
        subset=["job_title", "company", "skills"]
    )

    # Clean skills
    df["skills"] = df["skills"].str.lower()

    print("Data transformed successfully!")

    return df


# ==========================================
# ANALYSIS
# ==========================================

def analyze_data(df):

    print("\n" + "=" * 50)
    print("JOBPULSE ANALYTICS")
    print("=" * 50)

    # Total jobs
    print("\nTotal Jobs:", len(df))

    # Average salary
    avg_salary = df["salary"].mean()

    print(
        "Average Salary: ₹",
        round(avg_salary)
    )

    # Highest salary
    highest_salary = df["salary"].max()

    print(
        "Highest Salary: ₹",
        highest_salary
    )

    # Job count by location
    print("\nJobs by Location:")

    location_count = df["location"].value_counts()

    print(location_count)

    # Job count by company
    print("\nJobs by Company:")

    company_count = df["company"].value_counts()

    print(company_count)

    # Most demanded skills
    print("\nMost Demanded Skills:")

    all_skills = []

    for skill_list in df["skills"]:

        skills = skill_list.split(",")

        for skill in skills:
            all_skills.append(skill.strip())

    skill_count = Counter(all_skills)

    for skill, count in skill_count.most_common():

        print(
            f"{skill.title()} : {count} jobs"
        )


# ==========================================
# SKILL GAP ANALYZER
# ==========================================

def skill_gap_analysis():

    print("\n" + "=" * 50)
    print("AI-STYLE SKILL GAP ANALYZER")
    print("=" * 50)

    required_skills = {
        "python",
        "sql",
        "aws",
        "spark",
        "airflow",
        "pandas",
        "snowflake"
    }

    user_input = input(
        "\nEnter your skills separated by comma:\n"
    )

    user_skills = set()

    for skill in user_input.lower().split(","):
        user_skills.add(skill.strip())

    missing_skills = required_skills - user_skills

    print("\nYour Skills:")

    for skill in user_skills:
        print("✓", skill.title())

    print("\nSkills You Should Learn:")

    if missing_skills:

        for skill in missing_skills:
            print("→", skill.title())

    else:

        print(
            " Great! You already have all "
            "the important skills."
        )


# ==========================================
# LOAD
# ==========================================

def load_data(df):

    output_file = "jobpulse_clean_data.csv"

    df.to_csv(
        output_file,
        index=False
    )

    print(
        f"\nClean data saved to: {output_file}"
    )


# ==========================================
# MAIN ETL PIPELINE
# ==========================================

def main():

    print("\n JOBPULSE STARTED")

    # Extract
    df = extract_data()

    # Transform
    df = transform_data(df)

    # Analyze
    analyze_data(df)

    # Skill gap
    skill_gap_analysis()

    # Load
    load_data(df)

    print("\n" + "=" * 50)
    print(" JOBPULSE PIPELINE COMPLETED")
    print("=" * 50)


# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":
    main()