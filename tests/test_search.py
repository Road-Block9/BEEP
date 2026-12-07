import copy
from jobfeed.feed import normalize_city, search


SAMPLE_JOBS = [
    {
        "id": "J1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1",
    },
    {
        "id": "J2",
        "title": "Senior Data Analyst",
        "company": "Orbit Retail",
        "city": "PUNE",
        "experience": "3-5 years",
        "posted_on": "2026-11-25",
        "url": "https://x/2",
    },
    {
        "id": "J3",
        "title": "Backend Engineer",
        "company": "Quanta AI",
        "city": "bangalore",
        "experience": "Fresher",
        "posted_on": "2026-11-20",
        "url": "https://x/3",
    },
    {
        "id": "J4",
        "title": "Frontend Developer",
        "company": "Kite Finance",
        "city": "Delhi",
        "experience": "1-3 years",
        "posted_on": "2026-11-18",
        "url": "https://x/4",
    },
    {
        "id": "J5",
        "title": "Marketing Intern",
        "company": "Lotus Health",
        "city": "hyderabad",
        "experience": "Internship",
        "posted_on": "2026-11-22",
        "url": "https://x/5",
    },
]


def test_normalize_city_preserves_title_case_outside_aliases():
    assert normalize_city("hyderabad") == "Hyderabad"
    assert normalize_city("PUNE") == "Pune"
    assert normalize_city("new delhi") == "New Delhi"
    assert normalize_city("  remote ") == "Remote"


def test_search_defaults_to_fresher_only_and_newest_first():
    results = search(SAMPLE_JOBS)
    assert [j["id"] for j in results] == ["J5", "J3", "J4", "J1"]


def test_search_includes_experienced_when_fresher_only_false():
    results = search(SAMPLE_JOBS, fresher_only=False)
    assert [j["id"] for j in results] == ["J2", "J5", "J3", "J4", "J1"]


def test_search_city_filter_case_insensitive_and_aliases():
    assert [j["id"] for j in search(SAMPLE_JOBS, city="pune")] == ["J1"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="BENGALURU")] == ["J3"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="new delhi")] == ["J4"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="Pune", fresher_only=False)] == ["J2", "J1"]


def test_search_role_contains_case_insensitive():
    assert [j["id"] for j in search(SAMPLE_JOBS, role_contains="ANALYST")] == ["J1"]
    assert [j["id"] for j in search(SAMPLE_JOBS, role_contains="analyst", fresher_only=False)] == ["J2", "J1"]


def test_search_combined_filters():
    assert [j["id"] for j in search(SAMPLE_JOBS, city="PUNE", role_contains="data")] == ["J1"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="Hyderabad", role_contains="analyst")] == []


def test_search_blank_filters_are_unrestricted():
    assert search(SAMPLE_JOBS, city="   ", role_contains="") == search(SAMPLE_JOBS)


def test_search_no_matches_and_empty_dataset():
    assert search(SAMPLE_JOBS, city="Chennai") == []
    assert search([]) == []


def test_search_does_not_mutate_input():
    original = copy.deepcopy(SAMPLE_JOBS)
    results = search(SAMPLE_JOBS, fresher_only=False)
    assert SAMPLE_JOBS == original
    assert results[0] is not SAMPLE_JOBS[1]
