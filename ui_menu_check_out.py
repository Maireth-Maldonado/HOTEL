# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_check_outBfXLmF.ui'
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
    QPushButton, QSizePolicy, QWidget)
import icons_rc

class Ui_check_out(object):
    def setupUi(self, check_out):
        if not check_out.objectName():
            check_out.setObjectName(u"check_out")
        check_out.resize(698, 542)
        check_out.setMinimumSize(QSize(0, 0))
        check_out.setStyleSheet(u"QWidget {\n"
"	background-color: #dadada;\n"
"	color: white;\n"
"}\n"
"\n"
"QLabel {\n"
"	color: #1f1f1f;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	/*margin: 10px;*/\n"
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
"	background-color:rgb(53, 110, 74) ;\n"
"}\n"
"\n"
"QLineEdit {\n"
"	color: white;\n"
"	background-color: #1f1f1f;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"/*QComboBox{\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}*/\n"
"\n"
"QComboBox {\n"
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-"
                        "radius: 5px;\n"
"}\n"
"\n"
"QComboBox:focus {\n"
"	background: #cccccc;\n"
"	border: 1px solid rgb(79, 79, 79);\n"
"	border-radius: 5px;\n"
"	color: #000000;\n"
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
"	image: "
                        "url(:/icons/down.svg);\n"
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
"	background: #1f1f1f;\n"
"	border: 2px solid #1f1f1f;\n"
"}\n"
"\n"
"QDateEdit {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid white;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QDateEdit::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDateEdit::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QTimeEdit {\n"
"	color: white;\n"
"	background-color: #1f1f1f;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid white;\n"
"	font-size: 16px;\n"
""
                        "}\n"
"\n"
"QTimeEdit::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QTimeEdit::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDateTimeEdit {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QDateTimeEdit::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDateTimeEdit::down-button {\n"
"	background-color:transparent\n"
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
"}\n"
"\n"
"QCalendarWidget QTableView {\n"
"	background: #1f1f1f;\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	border: 2px solid #1f1f1f;;\n"
"}\n"
"\n"
"QCalendarWidget QToolButton {\n"
""
                        "	background: #1f1f1f;\n"
"	margin: 2px;\n"
"	padding: 2px;\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	border: 1px solid #121212;\n"
"	border-radius: 3px;\n"
"}\n"
"\n"
"QCalendarWidget QMenu {\n"
"	background: #1f1f1f;\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	border: 1px solid #121212;\n"
"}\n"
"\n"
"QCalendarWidget QWidget#qt_calendar_navigationbar {\n"
"	background: transparent;\n"
"	border-bottom: 0px solid #555;\n"
"}\n"
"\n"
"QCalendarWidget QAbstractItemView {\n"
"	selection-background-color: #f5f5f5;\n"
"	selection-color: black;\n"
"	alternate-background-color: #3a3a3a;\n"
"}")
        self.gridLayout = QGridLayout(check_out)
        self.gridLayout.setObjectName(u"gridLayout")
        self.contenedor = QWidget(check_out)
        self.contenedor.setObjectName(u"contenedor")
        self.gridLayout_2 = QGridLayout(self.contenedor)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.pb_confirmar = QPushButton(self.contenedor)
        self.pb_confirmar.setObjectName(u"pb_confirmar")

        self.gridLayout_2.addWidget(self.pb_confirmar, 7, 3, 1, 1)

        self.lbl_titulko = QLabel(self.contenedor)
        self.lbl_titulko.setObjectName(u"lbl_titulko")

        self.gridLayout_2.addWidget(self.lbl_titulko, 0, 0, 1, 4, Qt.AlignmentFlag.AlignHCenter)

        self.pb_limpiar = QPushButton(self.contenedor)
        self.pb_limpiar.setObjectName(u"pb_limpiar")

        self.gridLayout_2.addWidget(self.pb_limpiar, 7, 0, 1, 1)

        self.lbl_metodo = QLabel(self.contenedor)
        self.lbl_metodo.setObjectName(u"lbl_metodo")

        self.gridLayout_2.addWidget(self.lbl_metodo, 5, 0, 1, 1)

        self.cb_pago = QComboBox(self.contenedor)
        self.cb_pago.addItem("")
        self.cb_pago.addItem("")
        self.cb_pago.setObjectName(u"cb_pago")

        self.gridLayout_2.addWidget(self.cb_pago, 3, 3, 1, 1)

        self.lbl_pago = QLabel(self.contenedor)
        self.lbl_pago.setObjectName(u"lbl_pago")

        self.gridLayout_2.addWidget(self.lbl_pago, 3, 0, 1, 1)

        self.lbl_datos = QLabel(self.contenedor)
        self.lbl_datos.setObjectName(u"lbl_datos")

        self.gridLayout_2.addWidget(self.lbl_datos, 2, 0, 1, 2)

        self.cb_metodo = QComboBox(self.contenedor)
        self.cb_metodo.addItem("")
        self.cb_metodo.addItem("")
        self.cb_metodo.setObjectName(u"cb_metodo")

        self.gridLayout_2.addWidget(self.cb_metodo, 5, 3, 1, 1)

        self.cb_habitacion = QComboBox(self.contenedor)
        self.cb_habitacion.setObjectName(u"cb_habitacion")

        self.gridLayout_2.addWidget(self.cb_habitacion, 1, 2, 1, 2)

        self.lbl_seleccionar_hab = QLabel(self.contenedor)
        self.lbl_seleccionar_hab.setObjectName(u"lbl_seleccionar_hab")

        self.gridLayout_2.addWidget(self.lbl_seleccionar_hab, 1, 0, 1, 2)

        self.lbl_monto = QLabel(self.contenedor)
        self.lbl_monto.setObjectName(u"lbl_monto")

        self.gridLayout_2.addWidget(self.lbl_monto, 6, 0, 1, 1)


        self.gridLayout.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(check_out)

        QMetaObject.connectSlotsByName(check_out)
    # setupUi

    def retranslateUi(self, check_out):
        check_out.setWindowTitle(QCoreApplication.translate("check_out", u"Form", None))
        self.pb_confirmar.setText(QCoreApplication.translate("check_out", u"Confirmar salida y mandar a limpieza", None))
        self.lbl_titulko.setText(QCoreApplication.translate("check_out", u"Verificaci\u00f3n de Salidas", None))
        self.pb_limpiar.setText(QCoreApplication.translate("check_out", u"Limpiar datos", None))
        self.lbl_metodo.setText(QCoreApplication.translate("check_out", u"Seleccione Metodo de Pago", None))
        self.cb_pago.setItemText(0, QCoreApplication.translate("check_out", u"Si", None))
        self.cb_pago.setItemText(1, QCoreApplication.translate("check_out", u"No", None))

        self.lbl_pago.setText(QCoreApplication.translate("check_out", u"\u00bfYa est\u00e1 pago?", None))
        self.lbl_datos.setText(QCoreApplication.translate("check_out", u"Datos:", None))
        self.cb_metodo.setItemText(0, QCoreApplication.translate("check_out", u"Tarjeta", None))
        self.cb_metodo.setItemText(1, QCoreApplication.translate("check_out", u"Efectivo", None))

        self.lbl_seleccionar_hab.setText(QCoreApplication.translate("check_out", u"Seleccione la Habitaci\u00f3n", None))
        self.lbl_monto.setText(QCoreApplication.translate("check_out", u"Monto:", None))
    # retranslateUi

