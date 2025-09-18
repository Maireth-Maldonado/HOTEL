# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'agregar_habitacionBRuCkd.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_agregar_habitacion(object):
    def setupUi(self, agregar_habitacion):
        if not agregar_habitacion.objectName():
            agregar_habitacion.setObjectName(u"agregar_habitacion")
        agregar_habitacion.resize(534, 524)
        agregar_habitacion.setStyleSheet(u"QWidget {\n"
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
        self.centralwidget = QWidget(agregar_habitacion)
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
        self.lbl_capacidad = QLabel(self.widget)
        self.lbl_capacidad.setObjectName(u"lbl_capacidad")

        self.gridLayout_6.addWidget(self.lbl_capacidad, 4, 0, 1, 1)

        self.lbl_codigo = QLabel(self.widget)
        self.lbl_codigo.setObjectName(u"lbl_codigo")

        self.gridLayout_6.addWidget(self.lbl_codigo, 0, 0, 1, 1)

        self.lbl_estado = QLabel(self.widget)
        self.lbl_estado.setObjectName(u"lbl_estado")

        self.gridLayout_6.addWidget(self.lbl_estado, 2, 0, 1, 1)

        self.cb_agregar_estado = QComboBox(self.widget)
        self.cb_agregar_estado.addItem("")
        self.cb_agregar_estado.addItem("")
        self.cb_agregar_estado.addItem("")
        self.cb_agregar_estado.addItem("")
        self.cb_agregar_estado.setObjectName(u"cb_agregar_estado")

        self.gridLayout_6.addWidget(self.cb_agregar_estado, 2, 1, 1, 1)

        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_12, 1, 1, 1, 1)

        self.sp_agregar_capacidad = QSpinBox(self.widget)
        self.sp_agregar_capacidad.setObjectName(u"sp_agregar_capacidad")

        self.gridLayout_6.addWidget(self.sp_agregar_capacidad, 4, 1, 1, 1)

        self.verticalSpacer_15 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_15, 7, 1, 1, 1)

        self.dsp_agregar_precio = QDoubleSpinBox(self.widget)
        self.dsp_agregar_precio.setObjectName(u"dsp_agregar_precio")
        self.dsp_agregar_precio.setMaximum(10000.000000000000000)

        self.gridLayout_6.addWidget(self.dsp_agregar_precio, 6, 1, 1, 1)

        self.le_agregar_desc = QLineEdit(self.widget)
        self.le_agregar_desc.setObjectName(u"le_agregar_desc")

        self.gridLayout_6.addWidget(self.le_agregar_desc, 10, 1, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.cb_agregar_tipo = QComboBox(self.widget)
        self.cb_agregar_tipo.setObjectName(u"cb_agregar_tipo")
        self.cb_agregar_tipo.setMinimumSize(QSize(70, 0))
        self.cb_agregar_tipo.setMaximumSize(QSize(16777215, 16777215))

        self.horizontalLayout_5.addWidget(self.cb_agregar_tipo)


        self.gridLayout_6.addLayout(self.horizontalLayout_5, 8, 1, 1, 1)

        self.lbl_precio = QLabel(self.widget)
        self.lbl_precio.setObjectName(u"lbl_precio")

        self.gridLayout_6.addWidget(self.lbl_precio, 6, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.le_agregar_codigo = QLineEdit(self.widget)
        self.le_agregar_codigo.setObjectName(u"le_agregar_codigo")
        self.le_agregar_codigo.setMaxLength(6)

        self.horizontalLayout_4.addWidget(self.le_agregar_codigo)


        self.gridLayout_6.addLayout(self.horizontalLayout_4, 0, 1, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_14, 5, 1, 1, 1)

        self.lbl_tipo = QLabel(self.widget)
        self.lbl_tipo.setObjectName(u"lbl_tipo")

        self.gridLayout_6.addWidget(self.lbl_tipo, 8, 0, 1, 1)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_13, 3, 1, 1, 1)

        self.verticalSpacer_16 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_16, 9, 1, 1, 1)

        self.lbl_desc = QLabel(self.widget)
        self.lbl_desc.setObjectName(u"lbl_desc")

        self.gridLayout_6.addWidget(self.lbl_desc, 10, 0, 1, 1)

        self.actualizar = QPushButton(self.widget)
        self.actualizar.setObjectName(u"actualizar")
        self.actualizar.setMaximumSize(QSize(1, 1))
        self.actualizar.setStyleSheet(u"color: transparent;\n"
"background-color: transparent;")
        self.actualizar.setCheckable(True)

        self.gridLayout_6.addWidget(self.actualizar, 7, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout_6)

        self.pb_agregar_habitacion = QPushButton(self.widget)
        self.pb_agregar_habitacion.setObjectName(u"pb_agregar_habitacion")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_agregar_habitacion.setIcon(icon)
        self.pb_agregar_habitacion.setIconSize(QSize(20, 20))

        self.verticalLayout.addWidget(self.pb_agregar_habitacion, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        agregar_habitacion.setCentralWidget(self.centralwidget)

        self.retranslateUi(agregar_habitacion)

        QMetaObject.connectSlotsByName(agregar_habitacion)
    # setupUi

    def retranslateUi(self, agregar_habitacion):
        agregar_habitacion.setWindowTitle(QCoreApplication.translate("agregar_habitacion", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("agregar_habitacion", u"Agregar Habitacion", None))
        self.lbl_capacidad.setText(QCoreApplication.translate("agregar_habitacion", u"Capacidad", None))
        self.lbl_codigo.setText(QCoreApplication.translate("agregar_habitacion", u"Codigo", None))
        self.lbl_estado.setText(QCoreApplication.translate("agregar_habitacion", u"Estado", None))
        self.cb_agregar_estado.setItemText(0, QCoreApplication.translate("agregar_habitacion", u"Disponible", None))
        self.cb_agregar_estado.setItemText(1, QCoreApplication.translate("agregar_habitacion", u"Mantenimiento", None))
        self.cb_agregar_estado.setItemText(2, QCoreApplication.translate("agregar_habitacion", u"Ocupada", None))
        self.cb_agregar_estado.setItemText(3, QCoreApplication.translate("agregar_habitacion", u"Reservada", None))

        self.lbl_precio.setText(QCoreApplication.translate("agregar_habitacion", u"Precio X Hora", None))
        self.lbl_tipo.setText(QCoreApplication.translate("agregar_habitacion", u"Tipo", None))
        self.lbl_desc.setText(QCoreApplication.translate("agregar_habitacion", u"Descripcion", None))
        self.actualizar.setText(QCoreApplication.translate("agregar_habitacion", u"a", None))
        self.pb_agregar_habitacion.setText(QCoreApplication.translate("agregar_habitacion", u" Agregar", None))
    # retranslateUi

