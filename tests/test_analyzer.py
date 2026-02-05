from pathlib import Path

from malware_static_analyzer.analyzer import analyze_file


def test_analyze_file_on_readme():
    report = analyze_file(Path("README.md"), extract_file_strings=False)
    assert report["metadata"]["size_bytes"] > 0
    assert "md5" in report["hashes"]
