import ast
from pathlib import Path


PATH = Path(__file__).parents[1] / "contracts" / "DecentralizedCopyrightGate.py"
SOURCE = PATH.read_text(encoding="ascii")
TREE = ast.parse(SOURCE)
CLASS = next(node for node in TREE.body if isinstance(node, ast.ClassDef))


def segment(name):
    node = next(node for node in CLASS.body if isinstance(node, ast.FunctionDef) and node.name == name)
    return ast.get_source_segment(SOURCE, node)


def test_runner_header_and_contract_name():
    lines = SOURCE.splitlines()
    assert lines[0] == "# v0.2.16"
    assert lines[1] == '# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }'
    assert CLASS.name == PATH.stem


def test_contract_is_bilateral_and_role_bound():
    code = segment("attach_evidence")
    assert "CLAIMANT_ONLY" in code
    assert "CREATOR_ONLY" in code
    assert "EVIDENCE_ROLE_EXISTS" in code
    for role in ("ORIGINAL_WORK", "OWNERSHIP", "MARKET_HARM", "ACCUSED_WORK", "USE_CONTEXT", "PURPOSE"):
        assert role in SOURCE


def test_both_parties_must_seal():
    code = segment("seal_case")
    assert "INCOMPLETE_SIDE_EVIDENCE" in code
    assert "MANIFEST_MISMATCH" in code
    assert "dispute_claimant_sealed" in code
    assert "dispute_creator_sealed" in code


def test_nondeterminism_is_consensus_wrapped_and_committed():
    code = segment("adjudicate")
    assert "gl.nondet.web.get" in code
    assert "hashlib.sha256(response.body)" in code
    assert "gl.nondet.exec_prompt" in code
    assert "gl.eq_principle.prompt_comparative" in code


def test_four_factors_and_closed_output_are_required():
    code = segment("adjudicate")
    for field in ("factor_1", "factor_2", "factor_3", "factor_4", "standing", "confidence"):
        assert field in code
    assert "FAIR_USE|INFRINGEMENT|INSUFFICIENT_EVIDENCE" in code
    assert 'confidence != "HIGH" or standing != "VERIFIED"' in code


def test_royalty_execution_is_internal_allocation_not_fake_transfer():
    code = segment("adjudicate")
    assert 'allocation = "CREATOR"' in code
    assert 'allocation = "CLAIMANT"' in code
    assert "creator_allocated_units" in code
    assert "claimant_allocated_units" in code
    assert "emit_transfer" not in SOURCE


def test_public_signatures_are_bounded():
    for node in CLASS.body:
        if isinstance(node, ast.FunctionDef) and node.decorator_list:
            assert len(node.args.args) - 1 <= 6, node.name


def test_no_frontend_or_side_effect_entrypoint_in_contract():
    assert "if __name__" not in SOURCE
    assert "@gl.public.write.payable" not in SOURCE
