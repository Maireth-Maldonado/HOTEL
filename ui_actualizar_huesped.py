# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'actualizar_huespedkpIHZd.ui'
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
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
import icons_rc

class Ui_actualizar_huesped(object):
    def setupUi(self, actualizar_huesped):
        if not actualizar_huesped.objectName():
            actualizar_huesped.setObjectName(u"actualizar_huesped")
        actualizar_huesped.resize(460, 460)
        actualizar_huesped.setMinimumSize(QSize(460, 460))
        actualizar_huesped.setStyleSheet(u"QWidget {\n"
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
        self.centralwidget = QWidget(actualizar_huesped)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.lbl_titulo_actualizar_huesped = QLabel(self.centralwidget)
        self.lbl_titulo_actualizar_huesped.setObjectName(u"lbl_titulo_actualizar_huesped")

        self.verticalLayout_8.addWidget(self.lbl_titulo_actualizar_huesped, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.lbl_buscar_actualizar_huesped = QLabel(self.centralwidget)
        self.lbl_buscar_actualizar_huesped.setObjectName(u"lbl_buscar_actualizar_huesped")
        self.lbl_buscar_actualizar_huesped.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_7.addWidget(self.lbl_buscar_actualizar_huesped)

        self.buscar_prefijo = QComboBox(self.centralwidget)
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.setObjectName(u"buscar_prefijo")
        self.buscar_prefijo.setMaximumSize(QSize(55, 16777215))

        self.horizontalLayout_7.addWidget(self.buscar_prefijo)

        self.buscar_cedula = QLineEdit(self.centralwidget)
        self.buscar_cedula.setObjectName(u"buscar_cedula")

        self.horizontalLayout_7.addWidget(self.buscar_cedula)

        self.pb_buscar_cedula = QPushButton(self.centralwidget)
        self.pb_buscar_cedula.setObjectName(u"pb_buscar_cedula")

        self.horizontalLayout_7.addWidget(self.pb_buscar_cedula, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout_8.addLayout(self.horizontalLayout_7)

        self.gridLayout_8 = QGridLayout()
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.estatico_lbl_actualizar_huesped_nombre = QLabel(self.centralwidget)
        self.estatico_lbl_actualizar_huesped_nombre.setObjectName(u"estatico_lbl_actualizar_huesped_nombre")

        self.gridLayout_8.addWidget(self.estatico_lbl_actualizar_huesped_nombre, 0, 0, 1, 1)

        self.verticalSpacer_17 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_8.addItem(self.verticalSpacer_17, 1, 1, 1, 1)

        self.verticalSpacer_18 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_8.addItem(self.verticalSpacer_18, 3, 1, 1, 1)

        self.actualizar_apellido = QLineEdit(self.centralwidget)
        self.actualizar_apellido.setObjectName(u"actualizar_apellido")

        self.gridLayout_8.addWidget(self.actualizar_apellido, 2, 1, 1, 1)

        self.estatico_lbl_actualizar_huesped_apellido = QLabel(self.centralwidget)
        self.estatico_lbl_actualizar_huesped_apellido.setObjectName(u"estatico_lbl_actualizar_huesped_apellido")

        self.gridLayout_8.addWidget(self.estatico_lbl_actualizar_huesped_apellido, 2, 0, 1, 1)

        self.estatico_lbl_actualizar_huesped_email = QLabel(self.centralwidget)
        self.estatico_lbl_actualizar_huesped_email.setObjectName(u"estatico_lbl_actualizar_huesped_email")

        self.gridLayout_8.addWidget(self.estatico_lbl_actualizar_huesped_email, 6, 0, 1, 1)

        self.verticalSpacer_20 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_8.addItem(self.verticalSpacer_20, 5, 1, 1, 1)

        self.estatico_lbl_actualizar_huesped_telefono = QLabel(self.centralwidget)
        self.estatico_lbl_actualizar_huesped_telefono.setObjectName(u"estatico_lbl_actualizar_huesped_telefono")

        self.gridLayout_8.addWidget(self.estatico_lbl_actualizar_huesped_telefono, 4, 0, 1, 1)

        self.actualizar_email = QLineEdit(self.centralwidget)
        self.actualizar_email.setObjectName(u"actualizar_email")

        self.gridLayout_8.addWidget(self.actualizar_email, 6, 1, 1, 1)

        self.actualizar_nombre = QLineEdit(self.centralwidget)
        self.actualizar_nombre.setObjectName(u"actualizar_nombre")

        self.gridLayout_8.addWidget(self.actualizar_nombre, 0, 1, 1, 1)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.actualizar_pais = QComboBox(self.centralwidget)
        self.actualizar_pais.addItem("")
        self.actualizar_pais.addItem("")
        self.actualizar_pais.addItem("")
        self.actualizar_pais.setObjectName(u"actualizar_pais")
        self.actualizar_pais.setMinimumSize(QSize(70, 0))
        self.actualizar_pais.setMaximumSize(QSize(70, 16777215))
        self.actualizar_pais.setDuplicatesEnabled(False)

        self.horizontalLayout_6.addWidget(self.actualizar_pais)

        self.actualizar_telefono = QLineEdit(self.centralwidget)
        self.actualizar_telefono.setObjectName(u"actualizar_telefono")
        self.actualizar_telefono.setMaxLength(10)

        self.horizontalLayout_6.addWidget(self.actualizar_telefono)


        self.gridLayout_8.addLayout(self.horizontalLayout_6, 4, 1, 1, 1)


        self.verticalLayout_8.addLayout(self.gridLayout_8)

        self.pb_actualizar_huesped = QPushButton(self.centralwidget)
        self.pb_actualizar_huesped.setObjectName(u"pb_actualizar_huesped")
        icon = QIcon()
        icon.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_actualizar_huesped.setIcon(icon)
        self.pb_actualizar_huesped.setIconSize(QSize(20, 20))

        self.verticalLayout_8.addWidget(self.pb_actualizar_huesped, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addLayout(self.verticalLayout_8, 0, 0, 1, 1)

        actualizar_huesped.setCentralWidget(self.centralwidget)

        self.retranslateUi(actualizar_huesped)

        QMetaObject.connectSlotsByName(actualizar_huesped)
    # setupUi

    def retranslateUi(self, actualizar_huesped):
        actualizar_huesped.setWindowTitle(QCoreApplication.translate("actualizar_huesped", u"MainWindow", None))
        self.lbl_titulo_actualizar_huesped.setText(QCoreApplication.translate("actualizar_huesped", u"Actualizar Huesped", None))
        self.lbl_buscar_actualizar_huesped.setText(QCoreApplication.translate("actualizar_huesped", u"Buscar por Cedula", None))
        self.buscar_prefijo.setItemText(0, QCoreApplication.translate("actualizar_huesped", u"V-", None))
        self.buscar_prefijo.setItemText(1, QCoreApplication.translate("actualizar_huesped", u"E-", None))

        self.pb_buscar_cedula.setText(QCoreApplication.translate("actualizar_huesped", u"Buscar", None))
        self.estatico_lbl_actualizar_huesped_nombre.setText(QCoreApplication.translate("actualizar_huesped", u"Nombres", None))
        self.estatico_lbl_actualizar_huesped_apellido.setText(QCoreApplication.translate("actualizar_huesped", u"Apellidos", None))
        self.estatico_lbl_actualizar_huesped_email.setText(QCoreApplication.translate("actualizar_huesped", u"Email", None))
        self.estatico_lbl_actualizar_huesped_telefono.setText(QCoreApplication.translate("actualizar_huesped", u"Telefono", None))
        self.actualizar_pais.setItemText(0, QCoreApplication.translate("actualizar_huesped", u"+58 ", None))
        self.actualizar_pais.setItemText(1, QCoreApplication.translate("actualizar_huesped", u"+57 ", None))
        self.actualizar_pais.setItemText(2, QCoreApplication.translate("actualizar_huesped", u"+1 ", None))

        self.actualizar_pais.setCurrentText(QCoreApplication.translate("actualizar_huesped", u"+58 ", None))
        self.pb_actualizar_huesped.setText(QCoreApplication.translate("actualizar_huesped", u" Actualizar", None))
    # retranslateUi

