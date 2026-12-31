section .data
    duck db '<(o )___', 10, ' ( \_> /', 10, '  "~~~"', 10
    len equ $ - duck

section .text
    global main

main:
    mov rax, 1
    mov rdi, 1
    mov rsi, duck
    mov rdx, len
    syscall

    mov rax, 0
    ret
