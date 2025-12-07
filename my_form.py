# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(521, 429)
        palette = QPalette()
        brush = QBrush(QColor(255, 255, 255, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        brush1 = QBrush(QColor(15, 23, 42, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush1)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush1)
        MainWindow.setPalette(palette)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(90, -10, 331, 111))
        self.label.setTextInteractionFlags(Qt.LinksAccessibleByMouse)
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(120, 70, 231, 81))
        self.pushButton.setStyleSheet(u"background-color: #2563EB;\n"
"color: white;\n"
"border-radius: 8px;")
        self.pushButton.setCheckable(False)
        self.pushButton.setAutoRepeatDelay(300)
        self.pushButton.setAutoDefault(True)
        self.pushButton.setFlat(False)
        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(120, 160, 231, 81))
        self.pushButton_2.setStyleSheet(u"background-color: #2563EB;\n"
"color: white;\n"
"border-radius: 8px;")
        self.pushButton_2.setCheckable(False)
        self.pushButton_2.setAutoRepeatDelay(300)
        self.pushButton_2.setAutoDefault(True)
        self.pushButton_2.setFlat(False)
        self.pushButton_3 = QPushButton(self.centralwidget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(120, 250, 231, 81))
        self.pushButton_3.setStyleSheet(u"background-color: #2563EB;\n"
"color: white;\n"
"border-radius: 8px;")
        self.pushButton_3.setCheckable(False)
        self.pushButton_3.setAutoRepeatDelay(300)
        self.pushButton_3.setAutoDefault(True)
        self.pushButton_3.setFlat(False)
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(160, 300, 181, 111))
        self.label_2.setTextInteractionFlags(Qt.LinksAccessibleByMouse)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 521, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.pushButton.setDefault(False)
        self.pushButton_2.setDefault(False)
        self.pushButton_3.setDefault(False)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:22pt; font-weight:600; font-style:italic; color:#cbd5f5;\">\u0130\u015faret Dili Uygulamas\u0131 </span></p></body></html>", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"1- Modele \u00d6\u011fretme", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"2- Modeli E\u011fitme", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"3- Uygulama", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:16pt; font-weight:600; font-style:italic; color:#cbd5f5;\">Press q to exit </span></p></body></html>", None))
    # retranslateUi

