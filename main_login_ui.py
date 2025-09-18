# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_loginPEwSOR.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_MainWindowLogin(object):
    def setupUi(self, MainWindowLogin):
        if not MainWindowLogin.objectName():
            MainWindowLogin.setObjectName(u"MainWindowLogin")
        MainWindowLogin.resize(300, 500)
        MainWindowLogin.setMinimumSize(QSize(300, 500))
        MainWindowLogin.setStyleSheet(u"QWidget {\n"
"	background-color: #dadada;\n"
"	color: white;\n"
"}\n"
"\n"
"QLabel {\n"
"	color: #1f1f1f;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: #298b51;\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(53, 110, 74);\n"
"}\n"
"\n"
"QLineEdit {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"	font-size: 16px;\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QComboBox{\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QSpinBox::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
""
                        "QSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QDoubleSpinBox::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QRadioButton {\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"	width: 16px;\n"
"	height: 16px;\n"
"	border-radius: 10px;\n"
"	border: 2px solid gray;\n"
"	background: #333333;\n"
"}\n"
"    \n"
"QRadioButton::indicator:checked {\n"
"	background: #1f1f1f;\n"
"	border: 2px solid #1f1f1f;\n"
"}\n"
"\n"
"QTableWidget {\n"
"	background-color: #dadada;\n"
"	color: #1f1f1f;\n"
"	gridline-color:  #121212;\n"
"	alternate-background-color: #bbbbbb;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"	background-color: #f0eeee;\n"
"	border: 1px"
                        " solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.centralwidget = QWidget(MainWindowLogin)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.container = QWidget(self.centralwidget)
        self.container.setObjectName(u"container")
        self.container.setStyleSheet(u"")
        self.gridLayout = QGridLayout(self.container)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setHorizontalSpacing(6)
        self.gridLayout.setVerticalSpacing(30)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.container_bar = QWidget(self.container)
        self.container_bar.setObjectName(u"container_bar")
        self.container_bar.setMinimumSize(QSize(250, 0))
        self.verticalLayout_3 = QVBoxLayout(self.container_bar)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.datos_incorrectos = QLabel(self.container_bar)
        self.datos_incorrectos.setObjectName(u"datos_incorrectos")
        self.datos_incorrectos.setStyleSheet(u"color: red;")
        self.datos_incorrectos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.datos_incorrectos)


        self.gridLayout.addWidget(self.container_bar, 7, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)

        self.container_inputs = QWidget(self.container)
        self.container_inputs.setObjectName(u"container_inputs")
        self.container_inputs.setStyleSheet(u"")
        self.gridLayout_2 = QGridLayout(self.container_inputs)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setHorizontalSpacing(2)
        self.gridLayout_2.setVerticalSpacing(20)
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.enter_password_data = QLineEdit(self.container_inputs)
        self.enter_password_data.setObjectName(u"enter_password_data")
        self.enter_password_data.setMinimumSize(QSize(175, 50))
        self.enter_password_data.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout_2.addWidget(self.enter_password_data, 3, 1, 1, 1)

        self.lbl_username = QLabel(self.container_inputs)
        self.lbl_username.setObjectName(u"lbl_username")
        self.lbl_username.setMinimumSize(QSize(45, 45))
        self.lbl_username.setPixmap(QPixmap(u":/icons/usuario_logo.png"))

        self.gridLayout_2.addWidget(self.lbl_username, 1, 0, 1, 1)

        self.lbl_password = QLabel(self.container_inputs)
        self.lbl_password.setObjectName(u"lbl_password")
        self.lbl_password.setMinimumSize(QSize(45, 45))
        self.lbl_password.setPixmap(QPixmap(u":/icons/candado.png"))

        self.gridLayout_2.addWidget(self.lbl_password, 3, 0, 1, 1)

        self.enter_username_data = QLineEdit(self.container_inputs)
        self.enter_username_data.setObjectName(u"enter_username_data")
        self.enter_username_data.setMinimumSize(QSize(175, 50))
        self.enter_username_data.setMaximumSize(QSize(300, 16777215))
        self.enter_username_data.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.enter_username_data, 1, 1, 1, 1)


        self.gridLayout.addWidget(self.container_inputs, 1, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)

        self.container_logo = QWidget(self.container)
        self.container_logo.setObjectName(u"container_logo")
        self.container_logo.setMaximumSize(QSize(200, 135))
        self.verticalLayout = QVBoxLayout(self.container_logo)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.lbl_session = QLabel(self.container_logo)
        self.lbl_session.setObjectName(u"lbl_session")
        self.lbl_session.setMaximumSize(QSize(200, 135))
        self.lbl_session.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.lbl_session.setPixmap(QPixmap(u":/icons/hotel-final-2.png"))
        self.lbl_session.setScaledContents(False)
        self.lbl_session.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.lbl_session, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.container_logo, 0, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)

        self.container_button = QWidget(self.container)
        self.container_button.setObjectName(u"container_button")
        self.container_button.setMinimumSize(QSize(0, 50))
        self.container_button.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.verticalLayout_2 = QVBoxLayout(self.container_button)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, 0, 0, 0)
        self.btn_enter = QPushButton(self.container_button)
        self.btn_enter.setObjectName(u"btn_enter")
        self.btn_enter.setMinimumSize(QSize(100, 60))
        self.btn_enter.setMaximumSize(QSize(150, 50))

        self.verticalLayout_2.addWidget(self.btn_enter)


        self.gridLayout.addWidget(self.container_button, 3, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout.addWidget(self.container, 0, Qt.AlignmentFlag.AlignVCenter)

        MainWindowLogin.setCentralWidget(self.centralwidget)
        QWidget.setTabOrder(self.enter_username_data, self.enter_password_data)
        QWidget.setTabOrder(self.enter_password_data, self.btn_enter)

        self.retranslateUi(MainWindowLogin)

        QMetaObject.connectSlotsByName(MainWindowLogin)
    # setupUi

    def retranslateUi(self, MainWindowLogin):
        MainWindowLogin.setWindowTitle(QCoreApplication.translate("MainWindowLogin", u"Hotel Cariongo - Login", None))
        self.datos_incorrectos.setText("")
#if QT_CONFIG(tooltip)
        self.enter_password_data.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.enter_password_data.setPlaceholderText(QCoreApplication.translate("MainWindowLogin", u" Ingresar Contrase\u00f1a", None))
        self.lbl_username.setText("")
        self.lbl_password.setText("")
        self.enter_username_data.setPlaceholderText(QCoreApplication.translate("MainWindowLogin", u" Ingresar Usuario", None))
        self.lbl_session.setText("")
        self.btn_enter.setText(QCoreApplication.translate("MainWindowLogin", u"Ingresar", None))
    # retranslateUi

