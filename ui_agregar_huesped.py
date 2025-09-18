# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'agregar_huespedFjVPDE.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QVBoxLayout,
    QWidget)
import icons_rc

class Ui_agregar_huesped(object):
    def setupUi(self, agregar_huesped):
        if not agregar_huesped.objectName():
            agregar_huesped.setObjectName(u"agregar_huesped")
        agregar_huesped.resize(460, 460)
        agregar_huesped.setMinimumSize(QSize(460, 460))
        agregar_huesped.setStyleSheet(u"QWidget {\n"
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
"	background-color:transparent\n"
"}\n"
"\n"
"QSpinBox::down-arrow {\n"
"	background-color:transparent\n"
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
"	background: #1f1f1f;\n"
"	border: 2px solid #1f1f1f;\n"
"}\n"
"\n"
"QTable"
                        "Widget {\n"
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
        self.centralwidget = QWidget(agregar_huesped)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.lbl_titulo = QLabel(self.centralwidget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout_7.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.gridLayout_6 = QGridLayout()
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.lbl_email = QLabel(self.centralwidget)
        self.lbl_email.setObjectName(u"lbl_email")

        self.gridLayout_6.addWidget(self.lbl_email, 8, 0, 1, 1)

        self.agregar_apellido = QLineEdit(self.centralwidget)
        self.agregar_apellido.setObjectName(u"agregar_apellido")

        self.gridLayout_6.addWidget(self.agregar_apellido, 4, 1, 1, 1)

        self.agregar_email = QLineEdit(self.centralwidget)
        self.agregar_email.setObjectName(u"agregar_email")

        self.gridLayout_6.addWidget(self.agregar_email, 8, 1, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.cb_agregar_prefijo = QComboBox(self.centralwidget)
        self.cb_agregar_prefijo.addItem("")
        self.cb_agregar_prefijo.addItem("")
        self.cb_agregar_prefijo.setObjectName(u"cb_agregar_prefijo")
        self.cb_agregar_prefijo.setMaximumSize(QSize(55, 16777215))

        self.horizontalLayout_4.addWidget(self.cb_agregar_prefijo)

        self.sb_agregar_cedula = QSpinBox(self.centralwidget)
        self.sb_agregar_cedula.setObjectName(u"sb_agregar_cedula")
        self.sb_agregar_cedula.setMaximumSize(QSize(16777215, 16777215))
        self.sb_agregar_cedula.setMaximum(999999999)

        self.horizontalLayout_4.addWidget(self.sb_agregar_cedula)


        self.gridLayout_6.addLayout(self.horizontalLayout_4, 0, 1, 1, 1)

        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_12, 1, 1, 1, 1)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_13, 3, 1, 1, 1)

        self.lbl_cedula = QLabel(self.centralwidget)
        self.lbl_cedula.setObjectName(u"lbl_cedula")

        self.gridLayout_6.addWidget(self.lbl_cedula, 0, 0, 1, 1)

        self.verticalSpacer_16 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_16, 7, 1, 1, 1)

        self.lbl_nombres = QLabel(self.centralwidget)
        self.lbl_nombres.setObjectName(u"lbl_nombres")

        self.gridLayout_6.addWidget(self.lbl_nombres, 2, 0, 1, 1)

        self.agregar_nombre = QLineEdit(self.centralwidget)
        self.agregar_nombre.setObjectName(u"agregar_nombre")

        self.gridLayout_6.addWidget(self.agregar_nombre, 2, 1, 1, 1)

        self.lbl_apellidos = QLabel(self.centralwidget)
        self.lbl_apellidos.setObjectName(u"lbl_apellidos")

        self.gridLayout_6.addWidget(self.lbl_apellidos, 4, 0, 1, 1)

        self.lbl_telefono = QLabel(self.centralwidget)
        self.lbl_telefono.setObjectName(u"lbl_telefono")

        self.gridLayout_6.addWidget(self.lbl_telefono, 6, 0, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_14, 5, 1, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.agregar_pais = QComboBox(self.centralwidget)
        self.agregar_pais.addItem("")
        self.agregar_pais.addItem("")
        self.agregar_pais.addItem("")
        self.agregar_pais.setObjectName(u"agregar_pais")
        self.agregar_pais.setMinimumSize(QSize(70, 0))
        self.agregar_pais.setMaximumSize(QSize(90, 16777215))

        self.horizontalLayout_5.addWidget(self.agregar_pais)

        self.agregar_telefono = QLineEdit(self.centralwidget)
        self.agregar_telefono.setObjectName(u"agregar_telefono")
        self.agregar_telefono.setMaxLength(12)

        self.horizontalLayout_5.addWidget(self.agregar_telefono)


        self.gridLayout_6.addLayout(self.horizontalLayout_5, 6, 1, 1, 1)


        self.verticalLayout_7.addLayout(self.gridLayout_6)

        self.pb_agregar_huesped = QPushButton(self.centralwidget)
        self.pb_agregar_huesped.setObjectName(u"pb_agregar_huesped")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_agregar_huesped.setIcon(icon)
        self.pb_agregar_huesped.setIconSize(QSize(20, 20))

        self.verticalLayout_7.addWidget(self.pb_agregar_huesped, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addLayout(self.verticalLayout_7, 0, 0, 1, 1)

        agregar_huesped.setCentralWidget(self.centralwidget)

        self.retranslateUi(agregar_huesped)

        QMetaObject.connectSlotsByName(agregar_huesped)
    # setupUi

    def retranslateUi(self, agregar_huesped):
        agregar_huesped.setWindowTitle(QCoreApplication.translate("agregar_huesped", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("agregar_huesped", u"Agregar Huesped", None))
        self.lbl_email.setText(QCoreApplication.translate("agregar_huesped", u"Email", None))
        self.cb_agregar_prefijo.setItemText(0, QCoreApplication.translate("agregar_huesped", u"V-", None))
        self.cb_agregar_prefijo.setItemText(1, QCoreApplication.translate("agregar_huesped", u"E-", None))

        self.lbl_cedula.setText(QCoreApplication.translate("agregar_huesped", u"Cedula", None))
        self.lbl_nombres.setText(QCoreApplication.translate("agregar_huesped", u"Nombres", None))
        self.lbl_apellidos.setText(QCoreApplication.translate("agregar_huesped", u"Apellidos", None))
        self.lbl_telefono.setText(QCoreApplication.translate("agregar_huesped", u"Telefono", None))
        self.agregar_pais.setItemText(0, QCoreApplication.translate("agregar_huesped", u"VE +58", None))
        self.agregar_pais.setItemText(1, QCoreApplication.translate("agregar_huesped", u"CO +57", None))
        self.agregar_pais.setItemText(2, QCoreApplication.translate("agregar_huesped", u"US +1", None))

        self.agregar_telefono.setPlaceholderText("")
        self.pb_agregar_huesped.setText(QCoreApplication.translate("agregar_huesped", u" Agregar", None))
    # retranslateUi

