# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'consultar_huespedIrVyal.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_consultar_huesped(object):
    def setupUi(self, consultar_huesped):
        if not consultar_huesped.objectName():
            consultar_huesped.setObjectName(u"consultar_huesped")
        consultar_huesped.resize(460, 460)
        consultar_huesped.setMinimumSize(QSize(460, 460))
        consultar_huesped.setStyleSheet(u"QWidget {\n"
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
"	background-color: #217342;\n"
"}\n"
"\n"
"QLineEdit {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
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
""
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
"	border"
                        ": 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.centralwidget = QWidget(consultar_huesped)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.contenedor = QVBoxLayout()
        self.contenedor.setObjectName(u"contenedor")
        self.lbl_titulo = QLabel(self.centralwidget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.contenedor.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.buscador = QHBoxLayout()
        self.buscador.setObjectName(u"buscador")
        self.lbl_cedula = QLabel(self.centralwidget)
        self.lbl_cedula.setObjectName(u"lbl_cedula")
        self.lbl_cedula.setMaximumSize(QSize(160, 16777215))

        self.buscador.addWidget(self.lbl_cedula)

        self.buscar_prefijo = QComboBox(self.centralwidget)
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.addItem("")
        self.buscar_prefijo.setObjectName(u"buscar_prefijo")
        self.buscar_prefijo.setMaximumSize(QSize(40, 16777215))

        self.buscador.addWidget(self.buscar_prefijo)

        self.buscar_cedula = QLineEdit(self.centralwidget)
        self.buscar_cedula.setObjectName(u"buscar_cedula")

        self.buscador.addWidget(self.buscar_cedula)

        self.pb_buscar_cedula = QPushButton(self.centralwidget)
        self.pb_buscar_cedula.setObjectName(u"pb_buscar_cedula")

        self.buscador.addWidget(self.pb_buscar_cedula)


        self.contenedor.addLayout(self.buscador)

        self.campos = QGridLayout()
        self.campos.setObjectName(u"campos")
        self.lbl_email = QLabel(self.centralwidget)
        self.lbl_email.setObjectName(u"lbl_email")

        self.campos.addWidget(self.lbl_email, 7, 0, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.campos.addItem(self.horizontalSpacer, 8, 2, 1, 1)

        self.verticalSpacer_11 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.campos.addItem(self.verticalSpacer_11, 6, 2, 1, 1)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.campos.addItem(self.verticalSpacer_10, 4, 2, 1, 1)

        self.lbl_nombre = QLabel(self.centralwidget)
        self.lbl_nombre.setObjectName(u"lbl_nombre")

        self.campos.addWidget(self.lbl_nombre, 1, 0, 1, 1)

        self.consultar_apellido = QLabel(self.centralwidget)
        self.consultar_apellido.setObjectName(u"consultar_apellido")

        self.campos.addWidget(self.consultar_apellido, 3, 2, 1, 1)

        self.consultar_email = QLabel(self.centralwidget)
        self.consultar_email.setObjectName(u"consultar_email")

        self.campos.addWidget(self.consultar_email, 7, 2, 1, 1)

        self.lbl_telefono = QLabel(self.centralwidget)
        self.lbl_telefono.setObjectName(u"lbl_telefono")

        self.campos.addWidget(self.lbl_telefono, 5, 0, 1, 1)

        self.consultar_telefono = QLabel(self.centralwidget)
        self.consultar_telefono.setObjectName(u"consultar_telefono")

        self.campos.addWidget(self.consultar_telefono, 5, 2, 1, 1)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.campos.addItem(self.verticalSpacer_8, 2, 2, 1, 1)

        self.lbl_apellido = QLabel(self.centralwidget)
        self.lbl_apellido.setObjectName(u"lbl_apellido")

        self.campos.addWidget(self.lbl_apellido, 3, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.campos.addItem(self.verticalSpacer_2, 8, 1, 1, 1)

        self.consultar_nombre = QLabel(self.centralwidget)
        self.consultar_nombre.setObjectName(u"consultar_nombre")

        self.campos.addWidget(self.consultar_nombre, 1, 2, 1, 1)


        self.contenedor.addLayout(self.campos)

        self.pb_limpiar = QPushButton(self.centralwidget)
        self.pb_limpiar.setObjectName(u"pb_limpiar")

        self.contenedor.addWidget(self.pb_limpiar, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addLayout(self.contenedor, 0, 0, 1, 1)

        consultar_huesped.setCentralWidget(self.centralwidget)

        self.retranslateUi(consultar_huesped)

        QMetaObject.connectSlotsByName(consultar_huesped)
    # setupUi

    def retranslateUi(self, consultar_huesped):
        consultar_huesped.setWindowTitle(QCoreApplication.translate("consultar_huesped", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("consultar_huesped", u"Consultar Huesped", None))
        self.lbl_cedula.setText(QCoreApplication.translate("consultar_huesped", u"Buscar por Cedula", None))
        self.buscar_prefijo.setItemText(0, QCoreApplication.translate("consultar_huesped", u"V-", None))
        self.buscar_prefijo.setItemText(1, QCoreApplication.translate("consultar_huesped", u"E-", None))

        self.pb_buscar_cedula.setText(QCoreApplication.translate("consultar_huesped", u"Buscar", None))
        self.lbl_email.setText(QCoreApplication.translate("consultar_huesped", u"Email", None))
        self.lbl_nombre.setText(QCoreApplication.translate("consultar_huesped", u"Nombres", None))
        self.consultar_apellido.setText("")
        self.consultar_email.setText("")
        self.lbl_telefono.setText(QCoreApplication.translate("consultar_huesped", u"Telefono", None))
        self.consultar_telefono.setText("")
        self.lbl_apellido.setText(QCoreApplication.translate("consultar_huesped", u"Apellidos", None))
        self.consultar_nombre.setText("")
        self.pb_limpiar.setText(QCoreApplication.translate("consultar_huesped", u"Limpiar", None))
    # retranslateUi

