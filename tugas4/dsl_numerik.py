from pathlib import Path
from lark import Lark, Transformer, v_args

class NumericTypeInterpreter(Transformer):
    def __init__(self):
        super().__init__()
        self.symbols = {}
        self.functions = {}
        self.errors = []

    @v_args(inline=True)
    def int_lit(self, token):
        return ("int", int(token))

    @v_args(inline=True)
    def float_lit(self, token):
        return ("float", float(token))

    @v_args(inline=True)
    def str_lit(self, token):
        return ("str", str(token)[1:-1])

    @v_args(meta=True, inline=True)
    def var_ref(self, meta, name):
        name = str(name)
        if name not in self.symbols:
            self.errors.append(
                f"[NameError (scope)] baris {meta.line}: variabel '{name}' belum dideklarasikan."
            )
            return ("unknown", None)
        return (self.symbols[name], None)

    def _check_numeric_op(self, line, op, left, right):
        t_left, _ = left
        t_right, _ = right

        if t_left in ("error", "unknown") or t_right in ("error", "unknown"):
            return ("error", None)

        if t_left in ("int", "float") and t_right in ("int", "float"):
            if op == "/" or "float" in (t_left, t_right):
                return ("float", None)
            return ("int", None)

        self.errors.append(
            f"[TypeError (operator)] baris {line}: operator '{op}' tidak valid untuk '{t_left}' dan '{t_right}'."
        )
        return ("error", None)

    @v_args(meta=True, inline=True)
    def add(self, meta, left, right):
        return self._check_numeric_op(meta.line, "+", left, right)

    @v_args(meta=True, inline=True)
    def sub(self, meta, left, right):
        return self._check_numeric_op(meta.line, "-", left, right)

    @v_args(meta=True, inline=True)
    def mul(self, meta, left, right):
        return self._check_numeric_op(meta.line, "*", left, right)

    @v_args(meta=True, inline=True)
    def div(self, meta, left, right):
        return self._check_numeric_op(meta.line, "/", left, right)

    @v_args(meta=True, inline=True)
    def var_decl(self, meta, name, declared_type, expr_val):
        name = str(name)
        declared_type = str(declared_type)
        actual_type, _ = expr_val
        self.symbols[name] = declared_type

        if actual_type in ("error", "unknown"):
            return

        if declared_type != actual_type:
            if not (declared_type == "float" and actual_type == "int"):
                self.errors.append(
                    f"[TypeError (assignment)] baris {meta.line}: variabel '{name}' bertipe '{declared_type}', tetapi diisi '{actual_type}'."
                )

    @v_args(meta=True, inline=True)
    def func_def(self, meta, func_name, param_name, param_type, ret_type, expr_val):
        func_name, param_name = str(func_name), str(param_name)
        param_type, ret_type = str(param_type), str(ret_type)
        actual_ret_type, _ = expr_val

        self.functions[func_name] = (param_type, ret_type)
        if actual_ret_type in ("error", "unknown"):
            return

        if ret_type != actual_ret_type:
            if not (ret_type == "float" and actual_ret_type == "int"):
                # Baris return berada di dalam blok fungsi (umumnya meta.line + 1)
                ret_line = meta.end_line - 1 if meta.end_line > meta.line else meta.line
                self.errors.append(
                    f"[TypeError (return)] baris {ret_line}: fungsi '{func_name}' dideklarasikan -> {ret_type}, tetapi me-return '{actual_ret_type}'."
                )

    @v_args(meta=True, inline=True)
    def func_call(self, meta, func_name, arg_val):
        func_name = str(func_name)
        actual_arg_type, _ = arg_val

        if func_name not in self.functions:
            self.errors.append(
                f"[NameError (scope)] baris {meta.line}: fungsi '{func_name}' tidak ditemukan."
            )
            return

        if actual_arg_type in ("error", "unknown"):
            return

        expected_param_type, _ = self.functions[func_name]
        if expected_param_type != actual_arg_type:
            if not (expected_param_type == "float" and actual_arg_type == "int"):
                self.errors.append(
                    f"[TypeError (argumen)] baris {meta.line}: parameter '{func_name}' bertipe '{expected_param_type}', tetapi diberi '{actual_arg_type}'."
                )


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    parser = Lark.open(
        "grammar.lark",
        rel_to=__file__,
        parser="lalr",
        propagate_positions=True,
    )

    dsl_path = base_dir / "contoh.dsl"
    kode_dsl = dsl_path.read_text(encoding="utf-8")

    tree = parser.parse(kode_dsl)
    print("=== PARSE TREE (LARK) ===")
    print(tree.pretty())

    interpreter = NumericTypeInterpreter()
    interpreter.transform(tree)

    print(f"=== HASIL PENGECEKAN TIPE NUMERIK DSL ({len(interpreter.errors)} temuan) ===")
    if interpreter.errors:
        for err in interpreter.errors:
            print(err)
    else:
        print("Tidak ditemukan kesalahan tipe.")