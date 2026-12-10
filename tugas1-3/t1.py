import tree_sitter_python as tspython
from tree_sitter import Language, Parser

parser = Parser(Language(tspython.language()))

potongan = {
    "fungsi": b"def sapa(nama):\n    return nama\n",
    "if_else": b"if x > 0:\n    print(x)\nelse:\n    print(0)\n",
    "kelas": b"class Hewan:\n    def bicara(self):\n        return 'halo'\n",
    "rusak": b"def sapa(nama)\n    return nama\n",
}

for judul, kode in potongan.items():
    tree = parser.parse(kode)
    print("==", judul, "==")
    print(tree.root_node)
    print("has_error:", tree.root_node.has_error)
    print()

# Node anonim pada potongan fungsi
fn = parser.parse(potongan["fungsi"]).root_node.children[0]
print("== children dari function_definition ==")
for c in fn.children:
    print(c.type, "bernama" if c.is_named else "anonim")

# Perbandingan children vs named_children
print("jumlah children      :", len(fn.children))
print("jumlah named_children:", len(fn.named_children))
