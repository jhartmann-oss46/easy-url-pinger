from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_3c6e41():
    raw = [" foxtrot ", "echo\n", "  ", "delta"]
    assert process_data(raw) == ["foxtrot", "echo", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
