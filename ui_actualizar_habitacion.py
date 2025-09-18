# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'actualizar_habitacionViVwYl.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_actualizar_habitacion(object):
    def setupUi(self, actualizar_habitacion):
        if not actualizar_habitacion.objectName():
            actualizar_habitacion.setObjectName(u"actualizar_habitacion")
        actualizar_habitacion.resize(460, 460)
        actualizar_habitacion.setStyleSheet(u"QWidget {\n"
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
"QDoubleSpinBox {\n"
"	font-siz"
                        "e: 16px;\n"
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
        self.centralwidget = QWidget(actualizar_habitacion)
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
        self.lbl_codigo = QLabel(self.widget)
        self.lbl_codigo.setObjectName(u"lbl_codigo")
        self.lbl_codigo.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_7.addWidget(self.lbl_codigo)

        self.buscar_codigo = QLineEdit(self.widget)
        self.buscar_codigo.setObjectName(u"buscar_codigo")

        self.horizontalLayout_7.addWidget(self.buscar_codigo)

        self.pb_buscar_codigo = QPushButton(self.widget)
        self.pb_buscar_codigo.setObjectName(u"pb_buscar_codigo")

        self.horizontalLayout_7.addWidget(self.pb_buscar_codigo, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.gridLayout_6 = QGridLayout()
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.lbl_capacidad = QLabel(self.widget)
        self.lbl_capacidad.setObjectName(u"lbl_capacidad")

        self.gridLayout_6.addWidget(self.lbl_capacidad, 2, 0, 1, 1)

        self.actualizar = QPushButton(self.widget)
        self.actualizar.setObjectName(u"actualizar")
        self.actualizar.setMaximumSize(QSize(1, 1))
        self.actualizar.setStyleSheet(u"color: transparent;\n"
"background-color: transparent;")

        self.gridLayout_6.addWidget(self.actualizar, 3, 0, 1, 1)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_13, 1, 1, 1, 1)

        self.lbl_tipo = QLabel(self.widget)
        self.lbl_tipo.setObjectName(u"lbl_tipo")

        self.gridLayout_6.addWidget(self.lbl_tipo, 6, 0, 1, 1)

        self.cb_actualizar_estado = QComboBox(self.widget)
        self.cb_actualizar_estado.addItem("")
        self.cb_actualizar_estado.addItem("")
        self.cb_actualizar_estado.addItem("")
        self.cb_actualizar_estado.addItem("")
        self.cb_actualizar_estado.setObjectName(u"cb_actualizar_estado")

        self.gridLayout_6.addWidget(self.cb_actualizar_estado, 0, 1, 1, 1)

        self.sp_actualizar_capacidad = QSpinBox(self.widget)
        self.sp_actualizar_capacidad.setObjectName(u"sp_actualizar_capacidad")

        self.gridLayout_6.addWidget(self.sp_actualizar_capacidad, 2, 1, 1, 1)

        self.dsp_actualizar_precio = QDoubleSpinBox(self.widget)
        self.dsp_actualizar_precio.setObjectName(u"dsp_actualizar_precio")
        self.dsp_actualizar_precio.setMaximum(10000.000000000000000)

        self.gridLayout_6.addWidget(self.dsp_actualizar_precio, 4, 1, 1, 1)

        self.lbl_precio = QLabel(self.widget)
        self.lbl_precio.setObjectName(u"lbl_precio")

        self.gridLayout_6.addWidget(self.lbl_precio, 4, 0, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_14, 3, 1, 1, 1)

        self.verticalSpacer_15 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_15, 5, 1, 1, 1)

        self.cb_actualizar_tipo = QComboBox(self.widget)
        self.cb_actualizar_tipo.setObjectName(u"cb_actualizar_tipo")
        self.cb_actualizar_tipo.setMinimumSize(QSize(70, 0))
        self.cb_actualizar_tipo.setMaximumSize(QSize(16777215, 16777215))

        self.gridLayout_6.addWidget(self.cb_actualizar_tipo, 6, 1, 1, 1)

        self.le_actualizar_detalles = QLineEdit(self.widget)
        self.le_actualizar_detalles.setObjectName(u"le_actualizar_detalles")

        self.gridLayout_6.addWidget(self.le_actualizar_detalles, 10, 1, 1, 1)

        self.lbl_desc = QLabel(self.widget)
        self.lbl_desc.setObjectName(u"lbl_desc")

        self.gridLayout_6.addWidget(self.lbl_desc, 10, 0, 1, 1)

        self.lbl_estado = QLabel(self.widget)
        self.lbl_estado.setObjectName(u"lbl_estado")

        self.gridLayout_6.addWidget(self.lbl_estado, 0, 0, 1, 1)

        self.verticalSpacer_16 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_16, 9, 1, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout_6)

        self.pb_actualizar_habitacion = QPushButton(self.widget)
        self.pb_actualizar_habitacion.setObjectName(u"pb_actualizar_habitacion")
        self.pb_actualizar_habitacion.setStyleSheet(u"")
        icon = QIcon()
        icon.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_actualizar_habitacion.setIcon(icon)
        self.pb_actualizar_habitacion.setIconSize(QSize(20, 20))

        self.verticalLayout.addWidget(self.pb_actualizar_habitacion, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        actualizar_habitacion.setCentralWidget(self.centralwidget)

        self.retranslateUi(actualizar_habitacion)

        QMetaObject.connectSlotsByName(actualizar_habitacion)
    # setupUi

    def retranslateUi(self, actualizar_habitacion):
        actualizar_habitacion.setWindowTitle(QCoreApplication.translate("actualizar_habitacion", u"MainWindow", None))
        self.titulo.setText(QCoreApplication.translate("actualizar_habitacion", u"Actualizar Habitacion", None))
        self.lbl_codigo.setText(QCoreApplication.translate("actualizar_habitacion", u"Buscar por Codigo", None))
        self.pb_buscar_codigo.setText(QCoreApplication.translate("actualizar_habitacion", u"Buscar", None))
        self.lbl_capacidad.setText(QCoreApplication.translate("actualizar_habitacion", u"Capacidad", None))
        self.actualizar.setText(QCoreApplication.translate("actualizar_habitacion", u"PushButton", None))
        self.lbl_tipo.setText(QCoreApplication.translate("actualizar_habitacion", u"Tipo", None))
        self.cb_actualizar_estado.setItemText(0, QCoreApplication.translate("actualizar_habitacion", u"Disponible", None))
        self.cb_actualizar_estado.setItemText(1, QCoreApplication.translate("actualizar_habitacion", u"Mantenimiento", None))
        self.cb_actualizar_estado.setItemText(2, QCoreApplication.translate("actualizar_habitacion", u"Ocupada", None))
        self.cb_actualizar_estado.setItemText(3, QCoreApplication.translate("actualizar_habitacion", u"Reservada", None))

        self.lbl_precio.setText(QCoreApplication.translate("actualizar_habitacion", u"Precio X Noche", None))
        self.lbl_desc.setText(QCoreApplication.translate("actualizar_habitacion", u"Detalles", None))
        self.lbl_estado.setText(QCoreApplication.translate("actualizar_habitacion", u"Estado", None))
        self.pb_actualizar_habitacion.setText(QCoreApplication.translate("actualizar_habitacion", u" Actualizar", None))
    # retranslateUi

