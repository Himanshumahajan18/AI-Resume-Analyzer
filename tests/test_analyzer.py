from analyzer import analyze_resume, find_skills

def test_find_skills_detects_common_technologies():
    found = find_skills("Built APIs using Java, Spring Boot, MySQL and Docker.")
    assert "java" in found
    assert "spring boot" in found
    assert "mysql" in found
    assert "docker" in found

def test_analyze_resume_calculates_match_score():
    result = analyze_resume(
        "Java developer with Spring Boot and MySQL experience.",
        "Looking for Java, Spring Boot, Python and Docker."
    )
    assert result["matched"] == ["java", "spring boot"]
    assert result["missing"] == ["python", "docker"]
    assert result["match_score"] == 50

def test_no_detected_job_skills_returns_zero():
    result = analyze_resume("Some resume text", "Excellent communication and teamwork.")
    assert result["match_score"] == 0
