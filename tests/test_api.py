from app import app
from jobfeed.feed import is_fresher


def test_root_endpoint_describes_api():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "endpoints" in data
    assert "example" in data


def test_get_jobs_defaults_to_fresher_only_sorted_newest_first():
    client = app.test_client()
    resp = client.get("/jobs")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(is_fresher(j) for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_city_and_alias_filtering():
    client = app.test_client()
    pune = client.get("/jobs?city=Pune").get_json()
    assert len(pune) > 0
    assert all(j["city"] == "Pune" for j in pune)

    blr_alias = client.get("/jobs?city=bangalore").get_json()
    assert len(blr_alias) > 0
    assert all(j["city"] == "Bengaluru" for j in blr_alias)


def test_get_jobs_role_query_and_combined_filters():
    client = app.test_client()
    analysts = client.get("/jobs?q=analyst").get_json()
    assert len(analysts) > 0
    assert all("analyst" in j["title"].lower() for j in analysts)

    pune_analysts = client.get("/jobs?city=Pune&q=analyst").get_json()
    assert len(pune_analysts) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in pune_analysts)


def test_get_jobs_fresher_only_false_includes_experienced():
    client = app.test_client()
    fresher_count = len(client.get("/jobs").get_json())
    all_jobs = client.get("/jobs?fresher_only=false").get_json()
    assert len(all_jobs) > fresher_count
    assert any(not is_fresher(j) for j in all_jobs)


def test_get_jobs_no_matches_returns_empty_list_200():
    client = app.test_client()
    resp = client.get("/jobs?city=Atlantis")
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_get_jobs_invalid_fresher_only_returns_400():
    client = app.test_client()
    resp = client.get("/jobs?fresher_only=maybe")
    assert resp.status_code == 400
    data = resp.get_json()
    assert "error" in data
