; Nama fungsi
(function_definition name: (identifier) @nama_fungsi)

; Daftar parameter (jumlahnya dihitung di q.py)
(function_definition parameters: (parameters) @parameter_fungsi)

; Pemanggilan print
((call function: (identifier) @panggil_print)
  (#eq? @panggil_print "print"))

; Import biasa dan from ... import
(import_statement) @import
(import_from_statement) @import