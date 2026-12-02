import os
import random
import subprocess
from datetime import datetime, timedelta

years = [2020, 2021, 2022, 2023, 2024, 2025, 2026]

commit_ranges = {
    2020: (350, 380),
    2021: (350, 380),
    2022: (350, 380),
    2023: (350, 380),
    2024: (350, 380),
    2025: (350, 380),
    2026: (170, 190) 
}

commit_options = [0, 1, 2]
commit_weights = [0.10, 0.60, 0.30]


def run(cmd, env=None):
    subprocess.run(cmd, shell=True, env=env, check=False)


def generate_commits(start_date, end_date, target_commits):
    total_commits = 0

    dates = [
        start_date + timedelta(days=i)
        for i in range((end_date - start_date).days + 1)
    ]

    random.shuffle(dates)

    commit_distribution = {date: 0 for date in dates}

    while total_commits < target_commits:
        for commit_date in dates:
            if total_commits >= target_commits:
                break

            commits_today = random.choices(
                commit_options,
                weights=commit_weights
            )[0]

            commits_today = min(
                commits_today,
                target_commits - total_commits
            )

            commit_distribution[commit_date] += commits_today
            total_commits += commits_today

    for commit_date, commit_count in commit_distribution.items():

        for _ in range(commit_count):

            random_hour = random.randint(8, 23)
            random_minute = random.randint(0, 59)
            random_second = random.randint(0, 59)

            commit_datetime = commit_date.replace(
                hour=random_hour,
                minute=random_minute,
                second=random_second
            )

            iso_date = commit_datetime.strftime("%Y-%m-%dT%H:%M:%S")

            with open("test.txt", "a", encoding="utf-8") as f:
                f.write(f"Commit on {iso_date}\n")

            run("git add test.txt")

            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = iso_date
            env["GIT_COMMITTER_DATE"] = iso_date

            run(
                f'git commit --date="{iso_date}" '
                f'-m "Automated commit {iso_date}"',
                env=env
            )

            print(f"✔ Commit: {iso_date}")


for year in years:

    print(f"\n🚀 Processing {year}")

    start_date = datetime(year, 1, 1)

    if year == 2026:
        end_date = datetime.now() - timedelta(days=5)
    else:
        end_date = datetime(year, 12, 31)

    target_commits = random.randint(*commit_ranges[year])

    print(f"Target commits for {year}: {target_commits}")

    generate_commits(start_date, end_date, target_commits)

    run("git push -u origin main")

    print(f"✅ {year} completed and pushed!")

print("\n🎉 All commits generated successfully!")