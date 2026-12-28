// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

//// Replace this comment with your code.

//prev value in R1
@R1
M=0

(loop)

@KBD
D=M
@fill
D;JGT

//clear screen setting
@R0
M=0
@checktoogle
0;JMP

//fill screen setting
(fill)
@R0
M=-1

//check if have to toggle screen
//if prev and curr are equal, no need to toggle screen
(checktoogle)
@R1
D=M
@R0
D=D-M
@screentoogle
D;JNE
@END
0;JMP

(screentoogle)
@SCREEN
D=A
@i
M=D

(screenloop)
@i
D=M
@KBD
D=A-D

@END
D;JLE

@R0
D=M
@i
A=M
M=D

@i
D=M
D=D+1
M=D

@screenloop
0;JMP

(END)
@R0
D=M
@R1
M=D
@loop
0;JMP