import pytest
from typer.testing import CliRunner

from vmr2tei.main import app


@pytest.mark.parametrize("filename", ["notes.txt", "notes"])
def test_invalid_output_stops_before_requests(tmp_path, monkeypatch, filename):
    output = tmp_path / filename
    output.write_bytes(b"notes")

    def unexpected_request(url):
        pytest.fail("Invalid output should stop the conversion before the first request")

    monkeypatch.setattr("urllib.request.urlopen", unexpected_request)
    result = CliRunner().invoke(app, ["Acts", str(output)])

    assert result.exit_code == 1
    assert ".xml" in result.output
    assert output.read_bytes() == b"notes"
