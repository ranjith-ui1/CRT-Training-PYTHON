'''
Create class Candidate.
Store:
candidate_id
candidate_name
experience
skills
Eligibility Rules:
Select eligible candidates.
Reject others with reason.
Candidate with maximum skills:
Most common skill:
Print:
Selected candidates
Rejected candidates with reasons
Most common skill
'''
class Candidate:
    def __init__(self,
                 candidate_id,
                 candidate_name,
                 experience,
                 skills):
        self.candidate_id = candidate_id
        self.candidate_name = candidate_name
        self.experience = experience
        self.skills = skills


n = int(input())

candidates = []

skill_freq = {}

for _ in range(n):
    cid = input()
    cname = input()
    experience = int(input())
    skills = input().split(",")

    candidates.append(
        Candidate(
            cid,
            cname,
            experience,
            skills
        )
    )

    for skill in skills:
        skill_freq[skill] = skill_freq.get(skill, 0) + 1

print("Selected Candidates:")

selected = []

for c in candidates:

    reasons = []

    if "Python" not in c.skills:
        reasons.append("Python Missing")

    if c.experience < 2:
        reasons.append("Less Experience")

    if len(c.skills) < 3:
        reasons.append("Insufficient Skills")

    if len(reasons) == 0:
        selected.append(c)
        print(c.candidate_name)

print("Rejected Candidates:")

for c in candidates:

    reasons = []

    if "Python" not in c.skills:
        reasons.append("Python Missing")

    if c.experience < 2:
        reasons.append("Less Experience")

    if len(c.skills) < 3:
        reasons.append("Insufficient Skills")

    if reasons:
        print(c.candidate_name, "->",
              ", ".join(reasons))

max_skill_candidate = max(
    candidates,
    key=lambda c: len(c.skills)
)

most_common_skill = max(
    skill_freq,
    key=skill_freq.get
)

print("Candidate With Maximum Skills:",
      max_skill_candidate.candidate_name)

print("Most Common Skill:",
      most_common_skill)