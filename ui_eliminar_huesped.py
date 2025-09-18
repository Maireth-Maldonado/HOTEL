# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'eliminar_huespedehTDXb.ui'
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

class Ui_eliminar_huesped(object):
    def setupUi(self, eliminar_huesped):
        if not eliminar_huesped.objectName():
            eliminar_huesped.setObjectName(u"eliminar_huesped")
        eliminar_huesped.resize(460, 460)
        eliminar_huesped.setMinimumSize(QSize(460, 460))
        eliminar_huesped.setStyleSheet(u"QWidget {\n"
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
"	font-weight: bol"
                        "d;\n"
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
"	border: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.centralwidget = QWidget(eliminar_huesped)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setMinimumSize(QSize(0, 0))
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.lbl_titulo = QLabel(self.centralwidget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout_9.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.lbl_cedula = QLabel(self.centralwidget)
        self.lbl_cedula.setObjectName(u"lbl_cedula")
        self.lbl_cedula.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_9.addWidget(self.lbl_cedula)

        self.buscar_prefijo = QComboBox(self.centralwidget)
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.setObjectName(u"buscar_prefijo")
        self.buscar_prefijo.setMaximumSize(QSize(55, 16777215))

        self.horizontalLayout_9.addWidget(self.buscar_prefijo)

        self.buscar_cedula = QLineEdit(self.centralwidget)
        self.buscar_cedula.setObjectName(u"buscar_cedula")

        self.horizontalLayout_9.addWidget(self.buscar_cedula)

        self.pb_buscar_cedula = QPushButton(self.centralwidget)
        self.pb_buscar_cedula.setObjectName(u"pb_buscar_cedula")

        self.horizontalLayout_9.addWidget(self.pb_buscar_cedula, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout_9.addLayout(self.horizontalLayout_9)

        self.gridLayout_10 = QGridLayout()
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.eliminar_email = QLabel(self.centralwidget)
        self.eliminar_email.setObjectName(u"eliminar_email")

        self.gridLayout_10.addWidget(self.eliminar_email, 7, 1, 1, 1)

        self.lbl_email = QLabel(self.centralwidget)
        self.lbl_email.setObjectName(u"lbl_email")

        self.gridLayout_10.addWidget(self.lbl_email, 7, 0, 1, 1)

        self.eliminar_apellido = QLabel(self.centralwidget)
        self.eliminar_apellido.setObjectName(u"eliminar_apellido")

        self.gridLayout_10.addWidget(self.eliminar_apellido, 3, 1, 1, 1)

        self.verticalSpacer_23 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_10.addItem(self.verticalSpacer_23, 6, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_10.addItem(self.horizontalSpacer_2, 8, 1, 1, 1)

        self.verticalSpacer_24 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_10.addItem(self.verticalSpacer_24, 2, 1, 1, 1)

        self.eliminar_telefono = QLabel(self.centralwidget)
        self.eliminar_telefono.setObjectName(u"eliminar_telefono")

        self.gridLayout_10.addWidget(self.eliminar_telefono, 5, 1, 1, 1)

        self.eliminar_nombre = QLabel(self.centralwidget)
        self.eliminar_nombre.setObjectName(u"eliminar_nombre")

        self.gridLayout_10.addWidget(self.eliminar_nombre, 1, 1, 1, 1)

        self.lbl_nombre = QLabel(self.centralwidget)
        self.lbl_nombre.setObjectName(u"lbl_nombre")

        self.gridLayout_10.addWidget(self.lbl_nombre, 1, 0, 1, 1)

        self.verticalSpacer_21 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_10.addItem(self.verticalSpacer_21, 4, 1, 1, 1)

        self.lbl_telefono = QLabel(self.centralwidget)
        self.lbl_telefono.setObjectName(u"lbl_telefono")

        self.gridLayout_10.addWidget(self.lbl_telefono, 5, 0, 1, 1)

        self.lbl_apellido = QLabel(self.centralwidget)
        self.lbl_apellido.setObjectName(u"lbl_apellido")

        self.gridLayout_10.addWidget(self.lbl_apellido, 3, 0, 1, 1)


        self.verticalLayout_9.addLayout(self.gridLayout_10)

        self.pb_eliminar = QPushButton(self.centralwidget)
        self.pb_eliminar.setObjectName(u"pb_eliminar")
        icon = QIcon()
        icon.addFile(u":/icons/eliminarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.pb_eliminar, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addLayout(self.verticalLayout_9, 0, 0, 1, 1)

        eliminar_huesped.setCentralWidget(self.centralwidget)

        self.retranslateUi(eliminar_huesped)

        QMetaObject.connectSlotsByName(eliminar_huesped)
    # setupUi

    def retranslateUi(self, eliminar_huesped):
        eliminar_huesped.setWindowTitle(QCoreApplication.translate("eliminar_huesped", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("eliminar_huesped", u"Eliminar Huesped", None))
        self.lbl_cedula.setText(QCoreApplication.translate("eliminar_huesped", u"Buscar por Cedula", None))
        self.buscar_prefijo.setItemText(0, QCoreApplication.translate("eliminar_huesped", u"V-", None))
        self.buscar_prefijo.setItemText(1, QCoreApplication.translate("eliminar_huesped", u"E-", None))

        self.pb_buscar_cedula.setText(QCoreApplication.translate("eliminar_huesped", u"Buscar", None))
        self.eliminar_email.setText("")
        self.lbl_email.setText(QCoreApplication.translate("eliminar_huesped", u"Email", None))
        self.eliminar_apellido.setText("")
        self.eliminar_telefono.setText("")
        self.eliminar_nombre.setText("")
        self.lbl_nombre.setText(QCoreApplication.translate("eliminar_huesped", u"Nombres", None))
        self.lbl_telefono.setText(QCoreApplication.translate("eliminar_huesped", u"Telefono", None))
        self.lbl_apellido.setText(QCoreApplication.translate("eliminar_huesped", u"Apellidos", None))
        self.pb_eliminar.setText(QCoreApplication.translate("eliminar_huesped", u" Eliminar", None))
    # retranslateUi

