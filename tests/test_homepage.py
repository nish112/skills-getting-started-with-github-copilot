from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_homepage_serves_mock_staff_profile_and_existing_activities():
    response = client.get("/")

    assert response.status_code == 200
    assert '<details id="staff-profile">' in response.text
    assert '<summary aria-label="Staff profile">' in response.text
    assert 'aria-hidden="true"' in response.text
    for detail in (
        "Mock employee details for validation",
        "First Name",
        "Alex",
        "Last Name",
        "Morgan",
        "Email",
        "alex.morgan@example.com",
        "Employee Category",
        "Teaching Staff",
    ):
        assert detail in response.text
    assert 'id="activities-list"' in response.text
    assert 'id="signup-form"' in response.text


def test_stylesheet_uses_dark_red_instead_of_old_blue_theme():
    response = client.get("/static/styles.css")

    assert response.status_code == 200
    assert "--school-primary: #800020;" in response.text
    assert "background-color: var(--school-primary);" in response.text
    assert "color: var(--school-primary);" in response.text
    for old_color in ("#1a237e", "#0066cc", "#3949ab", "#eef3ff", "#d8e2ff",
                      "#d1ecf1", "#0c5460", "#bee5eb"):
        assert old_color not in response.text
