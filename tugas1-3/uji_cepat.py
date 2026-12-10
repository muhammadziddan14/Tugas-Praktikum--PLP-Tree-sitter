
import tree_sitter_python as tspython
from tree_sitter import Language, Parser

PY_LANGUAGE = Language(tspython.language())
parser = Parser(PY_LANGUAGE)

kode = b"""
def halo(nama):
    return nama

if True:
    print("Halo")
else:
    print("Tidak ada")

class Mahasiswa:
    def belajar(self):
        return "Belajar"
"""

tree = parser.parse(kode)

print(tree.root_node)


print("\n=== ROOT CHILDREN ===")
for child in tree.root_node.children:
    print(child.type, "| Named:", child.is_named)

print("\n=== ROOT NAMED CHILDREN ===")
for child in tree.root_node.named_children:
    print(child.type, "| Named:", child.is_named)



print("\n=== PERBANDINGAN CHILDREN ===")

assignment_code = parser.parse(b"x = 10\n")
assignment_node = assignment_code.root_node.named_children[0].named_children[0]

print("Children:")
for child in assignment_node.children:
    print(child.type, "| Named:", child.is_named)

print("\nNamed Children:")
for child in assignment_node.named_children:
    print(child.type, "| Named:", child.is_named)



print("\n=== PENGUJIAN SYNTAX ERROR ===")

kode_salah = b"""
def halo(nama)
    return nama
"""

tree_error = parser.parse(kode_salah)

print(tree_error.root_node)
print("\nApakah terdapat error?:", tree_error.root_node.has_error)

def cari_error(node):
    if node.type == "ERROR":
        print("Ditemukan ERROR:", node.start_point)
    
    if node.is_missing:
        print("Ditemukan MISSING:", node.type, node.start_point)

    for child in node.children:
        cari_error(child)

cari_error(tree_error.root_node)
