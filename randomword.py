#import
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QVBoxLayout,QHBoxLayout
from random import choice
#main app
app=QApplication([])
main_window=QWidget()
main_window.setWindowTitle("random word maker")
main_window.resize(1000,1000)
#create app objects
title=QLabel("random keyword")
text1=QLabel("?")
text2=QLabel("?")
text3=QLabel("?")
button1=QPushButton("click me")
button2=QPushButton("click me")
button3=QPushButton("click me")
my_choice=["maitri","prakash","asmita","manoj","aruna","rahul","dhruvi","dhruv","maulik"]
#design
master_layout=QVBoxLayout()
row1=QHBoxLayout()
row2=QHBoxLayout()
row3=QHBoxLayout()
row1.addWidget(title)
row2.addWidget(text1)
row2.addWidget(text2)
row2.addWidget(text3)
row3.addWidget(button1)
row3.addWidget(button2)
row3.addWidget(button3)

master_layout.addLayout(row1)
master_layout.addLayout(row2)
master_layout.addLayout(row3)
main_window.setLayout(master_layout)
#create
def random_word1():
    word=choice(my_choice)
    text1.setText(word)
def random_word2():
    word=choice(my_choice)
    text2.setText(word)
def random_word3():
    word=choice(my_choice)
    text3.setText(word)
#events
button1.clicked.connect(random_word1)
button2.clicked.connect(random_word2)
button3.clicked.connect(random_word3)

#show
main_window.show()
app.exec()