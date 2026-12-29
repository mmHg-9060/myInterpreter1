# myInterpreter1
My first language interpreter (Python)

## Syntax:
- `mov <dest> <src>`: Declares dest and initializes it with src.
- **Example**  
  good:
  ```sasm
  mov a 5
  ; Assigns 5 to a.
  mov b a
  ; Assigns a(5) to b.
  mov c "Hello"
  ; Assigns Hello (str) to c.
  ```
  bad:
  ```sasm
  mov a b
  ; Error: 'b' is not defined.
  mov mov 10
  ; Error: 'mov' is a reserved keyword.
  mov 1a 10
  ; Error: invalid variable name.
  ```
---
- `; <comment>`: Starts a single-line comment and is ignored by the interpreter.
- **Example**  
  good:
  ```sasm
  ; This is a single-line comment
  ```
  bad:
  ```sasm
  mov a 3 ; Error: Inline comments are not supported yet.
  ```
