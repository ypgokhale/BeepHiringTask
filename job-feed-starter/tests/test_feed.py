from jobfeed.feed import normalize_city, min_years, is_fresher, dedupe, search


def test_city_aliases_ignore_case():
    assert normalize_city("bangalore") == "Bengaluru"
    assert normalize_city("Bangalore") == "Bengaluru"
    assert normalize_city("PUNE") == "Pune"

def test_min_years_takes_the_lowest_number():
    assert min_years("0-2 yrs") == 0
    assert min_years("1-3 years") == 1
    assert min_years("5+ years") == 5

def test_dedupe_ignores_case_and_tracking_params():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "Acme Labs", "title": "DATA ANALYST", "city": "pune", "url": "https://x/1?utm_source=feed"}
    assert len(dedupe([a, b])) == 1

JOBS = [
    {"id": 1, "title": "Data Analyst",        "city": "Pune",      "experience": "0-2 yrs"},
    {"id": 2, "title": "Senior Analyst",      "city": "Pune",      "experience": "5+ yrs"},
    {"id": 3, "title": "Business Analyst",    "city": "Mumbai",    "experience": "Fresher"},
    {"id": 4, "title": "Software Engineer",   "city": "Pune",      "experience": "0-1 yrs"},
    {"id": 5, "title": "Analyst Intern",      "city": "Hyderabad", "experience": "Internship"},
    {"id": 6, "title": "Product Manager",     "city": "Pune",      "experience": "3 to 5 years"},
    {"id": 7, "title": "Analyst",             "city": "Pune",      "experience": ""},
]


def ids(results):
    return [j["id"] for j in results]


# --- fresher_only ---

def test_fresher_only_default_excludes_experienced_roles():
    assert ids(search(JOBS)) == [1, 3, 4, 5]


def test_fresher_only_false_returns_all_jobs():
    assert ids(search(JOBS, fresher_only=False)) == [1, 2, 3, 4, 5, 6, 7]


def test_fresher_only_excludes_unparsable_experience():
    # job 7 has no experience info -> min_years returns None -> excluded
    assert 7 not in ids(search(JOBS))


def test_fresher_only_includes_range_starting_at_zero():
    assert 1 in ids(search(JOBS))  # "0-2 yrs"


# --- city ---

def test_city_filter():
    assert ids(search(JOBS, city="Pune")) == [1, 4]


def test_city_is_case_insensitive_and_trimmed():
    assert ids(search(JOBS, city="  pUnE ")) == [1, 4]


def test_city_with_no_matches_returns_empty():
    assert search(JOBS, city="Delhi") == []


def test_city_is_exact_match_not_substring():
    assert search(JOBS, city="Pun") == []


# --- role_contains ---

def test_role_contains_matches_substring():
    assert ids(search(JOBS, role_contains="analyst")) == [1, 3, 5]


def test_role_contains_is_case_insensitive():
    assert ids(search(JOBS, role_contains="ANALYST")) == [1, 3, 5]


def test_role_contains_no_match_returns_empty():
    assert search(JOBS, role_contains="designer") == []


# --- combinations ---

def test_city_and_role_combined():
    assert ids(search(JOBS, city="Pune", role_contains="analyst")) == [1]


def test_all_filters_off_returns_everything():
    assert ids(search(JOBS, fresher_only=False, city=None, role_contains=None)) == [1, 2, 3, 4, 5, 6, 7]


def test_city_role_and_fresher_off():
    result = search(JOBS, city="Pune", role_contains="analyst", fresher_only=False)
    assert ids(result) == [1, 2, 7]


# --- edge cases ---

def test_empty_jobs_list():
    assert search([]) == []


def test_empty_string_filters_are_ignored():
    assert ids(search(JOBS, city="", role_contains="")) == [1, 3, 4, 5]


def test_job_missing_fields_does_not_crash():
    jobs = [{"id": 99}]
    assert search(jobs, fresher_only=False) == [{"id": 99}]
    assert search(jobs, city="Pune", fresher_only=False) == []


def test_input_list_is_not_mutated():
    snapshot = [dict(j) for j in JOBS]
    search(JOBS, city="Pune", role_contains="analyst")
    assert JOBS == snapshot


def test_returns_original_job_objects():
    result = search(JOBS, city="Mumbai")
    assert result[0] is JOBS[2]
