import ast
import sys


def validate(content: str, path_to_module: str):
    module_ast = ast.parse(content)
    checked_aliases_count = 0
    for module_content in module_ast.body:
        if isinstance(module_content, ast.ImportFrom) and module_content.names:

            correct_prefix = module_content.module.split(".")[-1]
            for alias in module_content.names:
                checked_aliases_count += 1

                correct_asname = correct_prefix + "_" + alias.name
                if alias.asname is not None and correct_asname != alias.asname:
                    sys.stderr.write(
                        f"{path_to_module}:{alias.lineno}:{alias.col_offset} WRONG ALIAS "
                        f"Expected '{correct_asname}' got '{alias.asname}'\n"
                    )

    sys.stdout.write(f"Checked {checked_aliases_count} import aliases.\n")
    sys.stdout.write("Finished :)\n")
