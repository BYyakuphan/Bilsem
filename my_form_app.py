import sys
from PySide6.QtWidgets import QApplication, QMainWindow , QMessageBox
from PySide6.QtCore import Qt
from my_form import Ui_MainWindow 
import bilsem
import cv2
import time

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.Qpushbutton)
        self.ui.pushButton_2.clicked.connect(self.Qpushbutton_2)
        self.ui.pushButton_3.clicked.connect(self.Qpushbutton_3)
    def Qpushbutton(self):
        bilsem.collect_data()
    def Qpushbutton_2(self):
        bilsem.train_and_save_svm_model()
        time.sleep(2)
        QMessageBox.information(self, "Bilgi", "Model Basariyla egitildi", QMessageBox.Ok)
    def Qpushbutton_3(self):
        bilsem.real_time_recognition()
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Q:
            QApplication.quit()

            
    

    
        
        
       
        
       
        

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())