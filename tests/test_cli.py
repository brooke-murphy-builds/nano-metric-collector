from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_e188dd():
    raw = [" prism ", "amber\n", "  ", "foxtrot"]
    assert process_data(raw) == ["prism", "amber", "foxtrot"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
