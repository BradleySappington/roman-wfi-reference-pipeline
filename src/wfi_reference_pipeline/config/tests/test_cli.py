from wfi_reference_pipeline.cli import main
from wfi_reference_pipeline.constants import CONFIG_ENV_VAR


def test_init_expands_home_directory(tmp_path, monkeypatch, capsys):
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv(CONFIG_ENV_VAR, "~/.config/wfi-reference-pipeline")
    monkeypatch.chdir(tmp_path)

    main()

    config_dir = home / ".config" / "wfi-reference-pipeline"
    assert (config_dir / "config.yml").is_file()
    assert (config_dir / "pipelines_config.yml").is_file()
    assert str(config_dir) in capsys.readouterr().out
    assert not (tmp_path / "~").exists()
