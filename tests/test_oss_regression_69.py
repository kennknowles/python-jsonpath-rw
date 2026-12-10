from jsonpath_rw import Fields, parse
from jsonpath_rw import parser as parser_module


def test_repeated_parse_reuses_the_parse_table(monkeypatch):
    build_parser = parser_module.ply.yacc.yacc
    builds = []

    def count_builds(*args, **kwargs):
        builds.append(1)
        return build_parser(*args, **kwargs)

    monkeypatch.setattr(parser_module.ply.yacc, "yacc", count_builds)

    assert parse("first") == Fields("first")
    initial_builds = len(builds)
    assert parse("second") == Fields("second")
    assert len(builds) == initial_builds
