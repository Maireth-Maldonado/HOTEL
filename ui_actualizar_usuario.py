# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'actualizar_usuarioMBayRm.ui'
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

class Ui_actualizar_usuario(object):
    def setupUi(self, actualizar_usuario):
        if not actualizar_usuario.objectName():
            actualizar_usuario.setObjectName(u"actualizar_usuario")
        actualizar_usuario.resize(387, 400)
        actualizar_usuario.setStyleSheet(u"QWidget {\n"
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
        self.centralwidget = QWidget(actualizar_usuario)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.titulo = QLabel(self.widget)
        self.titulo.setObjectName(u"titulo")

        self.verticalLayout.addWidget(self.titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.lbl_usuario = QLabel(self.widget)
        self.lbl_usuario.setObjectName(u"lbl_usuario")
        self.lbl_usuario.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_7.addWidget(self.lbl_usuario)

        self.buscar_usuario = QLineEdit(self.widget)
        self.buscar_usuario.setObjectName(u"buscar_usuario")

        self.horizontalLayout_7.addWidget(self.buscar_usuario)

        self.pb_buscar_usuario = QPushButton(self.widget)
        self.pb_buscar_usuario.setObjectName(u"pb_buscar_usuario")

        self.horizontalLayout_7.addWidget(self.pb_buscar_usuario, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.gridLayout_6 = QGridLayout()
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.cb_actualizar_rol = QComboBox(self.widget)
        self.cb_actualizar_rol.setObjectName(u"cb_actualizar_rol")
        self.cb_actualizar_rol.setMinimumSize(QSize(70, 0))
        self.cb_actualizar_rol.setMaximumSize(QSize(16777215, 16777215))

        self.gridLayout_6.addWidget(self.cb_actualizar_rol, 9, 0, 1, 1)

        self.le_actualizar_email = QLineEdit(self.widget)
        self.le_actualizar_email.setObjectName(u"le_actualizar_email")

        self.gridLayout_6.addWidget(self.le_actualizar_email, 4, 0, 1, 1)

        self.le_actualizar_contrasena = QLineEdit(self.widget)
        self.le_actualizar_contrasena.setObjectName(u"le_actualizar_contrasena")

        self.gridLayout_6.addWidget(self.le_actualizar_contrasena, 1, 0, 1, 1)

        self.lbl_email = QLabel(self.widget)
        self.lbl_email.setObjectName(u"lbl_email")

        self.gridLayout_6.addWidget(self.lbl_email, 3, 0, 1, 1)

        self.actualizar = QPushButton(self.widget)
        self.actualizar.setObjectName(u"actualizar")
        self.actualizar.setMaximumSize(QSize(1, 1))
        self.actualizar.setStyleSheet(u"color: transparent;\n"
"background-color: transparent;")

        self.gridLayout_6.addWidget(self.actualizar, 6, 0, 1, 1)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_13, 2, 0, 1, 2)

        self.lbl_rol = QLabel(self.widget)
        self.lbl_rol.setObjectName(u"lbl_rol")

        self.gridLayout_6.addWidget(self.lbl_rol, 7, 0, 2, 1)

        self.lbl_contrasena = QLabel(self.widget)
        self.lbl_contrasena.setObjectName(u"lbl_contrasena")

        self.gridLayout_6.addWidget(self.lbl_contrasena, 0, 0, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_14, 5, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout_6)

        self.pb_actualizar_usuario = QPushButton(self.widget)
        self.pb_actualizar_usuario.setObjectName(u"pb_actualizar_usuario")
        icon = QIcon()
        icon.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_actualizar_usuario.setIcon(icon)
        self.pb_actualizar_usuario.setIconSize(QSize(20, 20))

        self.verticalLayout.addWidget(self.pb_actualizar_usuario, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        actualizar_usuario.setCentralWidget(self.centralwidget)

        self.retranslateUi(actualizar_usuario)

        QMetaObject.connectSlotsByName(actualizar_usuario)
    # setupUi

    def retranslateUi(self, actualizar_usuario):
        actualizar_usuario.setWindowTitle(QCoreApplication.translate("actualizar_usuario", u"MainWindow", None))
        self.titulo.setText(QCoreApplication.translate("actualizar_usuario", u"Actualizar Usuario", None))
        self.lbl_usuario.setText(QCoreApplication.translate("actualizar_usuario", u"Buscar por Usuario", None))
        self.pb_buscar_usuario.setText(QCoreApplication.translate("actualizar_usuario", u"Buscar", None))
        self.lbl_email.setText(QCoreApplication.translate("actualizar_usuario", u"Email", None))
        self.actualizar.setText(QCoreApplication.translate("actualizar_usuario", u"PushButton", None))
        self.lbl_rol.setText(QCoreApplication.translate("actualizar_usuario", u"Rol", None))
        self.lbl_contrasena.setText(QCoreApplication.translate("actualizar_usuario", u"Contrase\u00f1a", None))
        self.pb_actualizar_usuario.setText(QCoreApplication.translate("actualizar_usuario", u" Actualizar", None))
    # retranslateUi

