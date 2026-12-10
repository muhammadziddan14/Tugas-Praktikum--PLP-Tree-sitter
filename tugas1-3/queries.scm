; Menangkap identifier
(identifier) @nama

; Menangkap nama fungsi
(function_definition
  name: (identifier) @nama_fungsi
)

; Menangkap parameter fungsi
(function_definition
  parameters: (parameters) @parameter_fungsi
)

; Menangkap pemanggilan print
(call
  function: (identifier) @fungsi
  (#eq? @fungsi "print")
)

; Menangkap import
(import_statement) @import