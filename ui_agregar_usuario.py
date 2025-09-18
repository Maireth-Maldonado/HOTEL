# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'agregar_usuariobSihMf.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import icons_rc

class Ui_agregar_usuario(object):
    def setupUi(self, agregar_usuario):
        if not agregar_usuario.objectName():
            agregar_usuario.setObjectName(u"agregar_usuario")
        agregar_usuario.resize(370, 400)
        agregar_usuario.setStyleSheet(u"QWidget {\n"
"	background-color: #dadada;\n"
"	color: black;\n"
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
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QComboBox {\n"
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QComboBox:focus {\n"
"	background: #cccccc;\n"
"	border: 1px solid rgb(79, 79, 79);\n"
"	border-radius: 5px;\n"
"	color: #00000"
                        "0;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"	border: 0px;\n"
"}\n"
"\n"
"QComboBox:on { \n"
"	border: 1px solid rgb(112, 112, 112);\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"	image: url(:/icons/down.svg);\n"
"	width: 12px;\n"
"	height: 12px;\n"
"	margin-right: 15px;\n"
"}\n"
"\n"
"QDoubleSpinBox {\n"
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QDoubleSpinBox::up-button {\n"
"	subcontrol-origin: border;\n"
"    subcontrol-position: top right;\n"
"    width: 20px;\n"
"    border-color: #B3B3B3;\n"
"    padding-right: 2px;\n"
"}\n"
"\n"
"QDoubleSpinBox::up-arrow {\n"
"	image: url(:/icons/up.svg);\n"
"	width: 8px;\n"
"    height: 8px;\n"
"}\n"
"\n"
"QDoubleSpinBox::down-arrow {\n"
"	image: url(:/icons/down.svg);\n"
"	width: 8px;\n"
"    height: 8px;\n"
"}\n"
"\n"
"QDoubleSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
""
                        "QSpinBox {\n"
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QSpinBox::up-button {\n"
"	subcontrol-origin: border;\n"
"    subcontrol-position: top right;\n"
"    width: 20px;\n"
"    border-color: #B3B3B3;\n"
"    padding-right: 2px;\n"
"}\n"
"\n"
"QSpinBox::up-arrow {\n"
"	image: url(:/icons/up.svg);\n"
"	width: 8px;\n"
"    height: 8px;\n"
"}\n"
"\n"
"QSpinBox::down-arrow {\n"
"	image: url(:/icons/down.svg);\n"
"	width: 8px;\n"
"    height: 8px;\n"
"}\n"
"\n"
"QSpinBox::down-button {\n"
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
""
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
"	border: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.centralwidget = QWidget(agregar_usuario)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setSpacing(6)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.lbl_titulo = QLabel(self.widget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.gridLayout_6 = QGridLayout()
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_14, 6, 0, 1, 4)

        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_12, 1, 0, 1, 4)

        self.lbl_email = QLabel(self.widget)
        self.lbl_email.setObjectName(u"lbl_email")

        self.gridLayout_6.addWidget(self.lbl_email, 4, 0, 2, 1)

        self.lbl_usuario = QLabel(self.widget)
        self.lbl_usuario.setObjectName(u"lbl_usuario")

        self.gridLayout_6.addWidget(self.lbl_usuario, 0, 0, 1, 1)

        self.actualizar = QPushButton(self.widget)
        self.actualizar.setObjectName(u"actualizar")
        self.actualizar.setMaximumSize(QSize(1, 1))
        self.actualizar.setStyleSheet(u"color: transparent;\n"
"background-color: transparent;")
        self.actualizar.setCheckable(True)

        self.gridLayout_6.addWidget(self.actualizar, 9, 0, 1, 1)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_13, 3, 0, 1, 4)

        self.lbl_contrasena = QLabel(self.widget)
        self.lbl_contrasena.setObjectName(u"lbl_contrasena")

        self.gridLayout_6.addWidget(self.lbl_contrasena, 2, 0, 1, 1)

        self.cb_agregar_rol = QComboBox(self.widget)
        self.cb_agregar_rol.setObjectName(u"cb_agregar_rol")

        self.gridLayout_6.addWidget(self.cb_agregar_rol, 7, 1, 2, 3)

        self.lbl_rol = QLabel(self.widget)
        self.lbl_rol.setObjectName(u"lbl_rol")

        self.gridLayout_6.addWidget(self.lbl_rol, 7, 0, 2, 1)

        self.le_agregar_email = QLineEdit(self.widget)
        self.le_agregar_email.setObjectName(u"le_agregar_email")
        self.le_agregar_email.setMaxLength(255)

        self.gridLayout_6.addWidget(self.le_agregar_email, 4, 1, 2, 3)

        self.le_agregar_contrasena = QLineEdit(self.widget)
        self.le_agregar_contrasena.setObjectName(u"le_agregar_contrasena")
        self.le_agregar_contrasena.setMaxLength(255)
        self.le_agregar_contrasena.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout_6.addWidget(self.le_agregar_contrasena, 2, 1, 1, 3)

        self.le_agregar_usuario = QLineEdit(self.widget)
        self.le_agregar_usuario.setObjectName(u"le_agregar_usuario")
        self.le_agregar_usuario.setMaxLength(48)

        self.gridLayout_6.addWidget(self.le_agregar_usuario, 0, 1, 1, 3)


        self.verticalLayout.addLayout(self.gridLayout_6)

        self.pb_agregar_usuario = QPushButton(self.widget)
        self.pb_agregar_usuario.setObjectName(u"pb_agregar_usuario")

        self.verticalLayout.addWidget(self.pb_agregar_usuario, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        agregar_usuario.setCentralWidget(self.centralwidget)

        self.retranslateUi(agregar_usuario)

        QMetaObject.connectSlotsByName(agregar_usuario)
    # setupUi

    def retranslateUi(self, agregar_usuario):
        agregar_usuario.setWindowTitle(QCoreApplication.translate("agregar_usuario", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("agregar_usuario", u"Agregar Usuario", None))
        self.lbl_email.setText(QCoreApplication.translate("agregar_usuario", u"Email", None))
        self.lbl_usuario.setText(QCoreApplication.translate("agregar_usuario", u"Usuario", None))
        self.actualizar.setText(QCoreApplication.translate("agregar_usuario", u"a", None))
        self.lbl_contrasena.setText(QCoreApplication.translate("agregar_usuario", u"Contrase\u00f1a", None))
        self.lbl_rol.setText(QCoreApplication.translate("agregar_usuario", u"Rol", None))
        self.pb_agregar_usuario.setText(QCoreApplication.translate("agregar_usuario", u"Agregar", None))
    # retranslateUi

