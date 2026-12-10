required = {"python", "git"}
entered_text = " python SQL python "
entered_skills = set(entered_text.strip().lower().split())
is_ready = required <= entered_skills
missing = sorted(required - entered_skills)
extra = sorted(entered_skills - required)
print("Ready:", is_ready)
print("Missing:", missing)
print("Extra:", extra)