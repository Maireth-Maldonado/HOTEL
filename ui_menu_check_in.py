# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_check_iniqXKrp.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDoubleSpinBox,
    QGridLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QWidget)
import icons_rc

class Ui_check_in(object):
    def setupUi(self, check_in):
        if not check_in.objectName():
            check_in.setObjectName(u"check_in")
        check_in.resize(698, 542)
        check_in.setMinimumSize(QSize(0, 0))
        check_in.setStyleSheet(u"QWidget {\n"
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
"	background-color: #bbbbbb;\n"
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
"	border-radius: 5"
                        "px;\n"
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
"	image: url(:/ico"
                        "ns/down.svg);\n"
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
"}\n"
""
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
"	back"
                        "ground: #1f1f1f;\n"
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
        self.gridLayout = QGridLayout(check_in)
        self.gridLayout.setObjectName(u"gridLayout")
        self.contenedor = QWidget(check_in)
        self.contenedor.setObjectName(u"contenedor")
        self.gridLayout_2 = QGridLayout(self.contenedor)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalSpacer_8 = QSpacerItem(20, 26, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_8, 1, 0, 1, 1)

        self.agregar_registro = QPushButton(self.contenedor)
        self.agregar_registro.setObjectName(u"agregar_registro")
        self.agregar_registro.setStyleSheet(u"QPushButton::hover {\n"
"	background-color: rgb(53, 110, 74);\n"
"}")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.agregar_registro.setIcon(icon)
        self.agregar_registro.setIconSize(QSize(20, 20))

        self.gridLayout_2.addWidget(self.agregar_registro, 2, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)

        self.pb_eliminar = QPushButton(self.contenedor)
        self.pb_eliminar.setObjectName(u"pb_eliminar")
        self.pb_eliminar.setStyleSheet(u"QPushButton {\n"
"	background-color: #fd7e14;\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(208, 103, 16);\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/icons/reporte.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon1)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.gridLayout_2.addWidget(self.pb_eliminar, 2, 1, 1, 1, Qt.AlignmentFlag.AlignHCenter)

        self.gridLayout_4 = QGridLayout()
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_4, 15, 2, 1, 1)

        self.lbl_cliente = QLabel(self.contenedor)
        self.lbl_cliente.setObjectName(u"lbl_cliente")

        self.gridLayout_4.addWidget(self.lbl_cliente, 0, 0, 2, 1)

        self.tipo_habitacion = QComboBox(self.contenedor)
        self.tipo_habitacion.setObjectName(u"tipo_habitacion")
        self.tipo_habitacion.setEnabled(True)
        self.tipo_habitacion.setMinimumSize(QSize(0, 30))
        self.tipo_habitacion.setStyleSheet(u"color: rgb(0,0,0);")

        self.gridLayout_4.addWidget(self.tipo_habitacion, 2, 2, 2, 1)

        self.fecha_entrada = QDateEdit(self.contenedor)
        self.fecha_entrada.setObjectName(u"fecha_entrada")
        self.fecha_entrada.setMinimumSize(QSize(0, 30))
        self.fecha_entrada.setCalendarPopup(True)

        self.gridLayout_4.addWidget(self.fecha_entrada, 7, 2, 2, 1)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_10, 9, 0, 2, 1)

        self.cliente = QComboBox(self.contenedor)
        self.cliente.setObjectName(u"cliente")
        self.cliente.setMinimumSize(QSize(0, 30))
        self.cliente.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.cliente.setEditable(False)
        self.cliente.setDuplicatesEnabled(True)

        self.gridLayout_4.addWidget(self.cliente, 2, 0, 1, 1)

        self.lbl_abono = QLabel(self.contenedor)
        self.lbl_abono.setObjectName(u"lbl_abono")

        self.gridLayout_4.addWidget(self.lbl_abono, 16, 2, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer, 4, 2, 1, 1)

        self.fecha_reserva = QDateEdit(self.contenedor)
        self.fecha_reserva.setObjectName(u"fecha_reserva")
        self.fecha_reserva.setEnabled(False)
        self.fecha_reserva.setMinimumSize(QSize(0, 30))
        self.fecha_reserva.setCalendarPopup(True)

        self.gridLayout_4.addWidget(self.fecha_reserva, 7, 0, 2, 1)

        self.verticalSpacer_11 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_11, 15, 0, 1, 1)

        self.lbl_fecha_entrada = QLabel(self.contenedor)
        self.lbl_fecha_entrada.setObjectName(u"lbl_fecha_entrada")

        self.gridLayout_4.addWidget(self.lbl_fecha_entrada, 6, 2, 1, 1)

        self.label = QLabel(self.contenedor)
        self.label.setObjectName(u"label")

        self.gridLayout_4.addWidget(self.label, 6, 0, 1, 1)

        self.pago = QComboBox(self.contenedor)
        self.pago.addItem("")
        self.pago.addItem("")
        self.pago.setObjectName(u"pago")
        self.pago.setEnabled(True)
        self.pago.setMinimumSize(QSize(0, 30))
        self.pago.setStyleSheet(u"color: rgb(0,0,0);")

        self.gridLayout_4.addWidget(self.pago, 17, 0, 1, 1)

        self.lbl_pago = QLabel(self.contenedor)
        self.lbl_pago.setObjectName(u"lbl_pago")

        self.gridLayout_4.addWidget(self.lbl_pago, 16, 0, 1, 1)

        self.abono = QDoubleSpinBox(self.contenedor)
        self.abono.setObjectName(u"abono")
        self.abono.setEnabled(True)
        self.abono.setMinimumSize(QSize(0, 30))

        self.gridLayout_4.addWidget(self.abono, 17, 2, 1, 1)

        self.actualizar = QPushButton(self.contenedor)
        self.actualizar.setObjectName(u"actualizar")
        self.actualizar.setMaximumSize(QSize(1, 1))
        self.actualizar.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.gridLayout_4.addWidget(self.actualizar, 2, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_2, 4, 0, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_3, 9, 2, 2, 1)

        self.lbl_tipo_hab = QLabel(self.contenedor)
        self.lbl_tipo_hab.setObjectName(u"lbl_tipo_hab")

        self.gridLayout_4.addWidget(self.lbl_tipo_hab, 0, 2, 2, 1)

        self.lbl_habitacion = QLabel(self.contenedor)
        self.lbl_habitacion.setObjectName(u"lbl_habitacion")

        self.gridLayout_4.addWidget(self.lbl_habitacion, 11, 2, 2, 1)

        self.lbl_fecha_salida = QLabel(self.contenedor)
        self.lbl_fecha_salida.setObjectName(u"lbl_fecha_salida")

        self.gridLayout_4.addWidget(self.lbl_fecha_salida, 11, 0, 3, 1)

        self.fecha_salida = QDateEdit(self.contenedor)
        self.fecha_salida.setObjectName(u"fecha_salida")
        self.fecha_salida.setMinimumSize(QSize(0, 30))
        self.fecha_salida.setCalendarPopup(True)

        self.gridLayout_4.addWidget(self.fecha_salida, 14, 0, 1, 1)

        self.habitacion = QComboBox(self.contenedor)
        self.habitacion.addItem("")
        self.habitacion.setObjectName(u"habitacion")
        self.habitacion.setEnabled(True)
        self.habitacion.setMinimumSize(QSize(0, 30))
        self.habitacion.setStyleSheet(u"color: rgb(0,0,0);")

        self.gridLayout_4.addWidget(self.habitacion, 14, 2, 1, 1)

        self.horizontalSpacer = QSpacerItem(10, 10, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer, 11, 1, 2, 1)


        self.gridLayout_2.addLayout(self.gridLayout_4, 0, 0, 1, 2)


        self.gridLayout.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(check_in)

        QMetaObject.connectSlotsByName(check_in)
    # setupUi

    def retranslateUi(self, check_in):
        check_in.setWindowTitle(QCoreApplication.translate("check_in", u"Form", None))
        self.agregar_registro.setText(QCoreApplication.translate("check_in", u" Agregar Registro", None))
        self.pb_eliminar.setText(QCoreApplication.translate("check_in", u" Generar Reporte", None))
        self.lbl_cliente.setText(QCoreApplication.translate("check_in", u"Cliente", None))
        self.lbl_abono.setText(QCoreApplication.translate("check_in", u"Abono", None))
        self.lbl_fecha_entrada.setText(QCoreApplication.translate("check_in", u"Fecha de Entrada", None))
        self.label.setText(QCoreApplication.translate("check_in", u"Fecha de reserva", None))
        self.pago.setItemText(0, QCoreApplication.translate("check_in", u"Pagar al salir", None))
        self.pago.setItemText(1, QCoreApplication.translate("check_in", u"Abonar", None))

        self.lbl_pago.setText(QCoreApplication.translate("check_in", u"Pago", None))
        self.actualizar.setText(QCoreApplication.translate("check_in", u"PushButton", None))
        self.lbl_tipo_hab.setText(QCoreApplication.translate("check_in", u"Tipo de Habitacion", None))
        self.lbl_habitacion.setText(QCoreApplication.translate("check_in", u"Habitacion", None))
        self.lbl_fecha_salida.setText(QCoreApplication.translate("check_in", u"Fecha de Salida", None))
        self.habitacion.setItemText(0, QCoreApplication.translate("check_in", u"hola", None))

    # retranslateUi

