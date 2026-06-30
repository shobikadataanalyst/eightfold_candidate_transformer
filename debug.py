from pathlib import Path

from parsers.csv_parser import CSVParser

parser = CSVParser()

records = parser.parse(
    Path("sample_data/recruiter_export.csv")
)

candidate = records[0].candidate

print(candidate.full_name)
print(candidate.emails)
print(candidate.phones)

print(candidate.skills)
for skill in candidate.skills:
    print(skill.name)