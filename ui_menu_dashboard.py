# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_dashboardsBPnbp.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
import icons_rc

class Ui_dashboard(object):
    def setupUi(self, dashboard):
        if not dashboard.objectName():
            dashboard.setObjectName(u"dashboard")
        dashboard.resize(668, 500)
        dashboard.setStyleSheet(u"QWidget {\n"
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
"QPushButton::hover {\n"
"	background-color: #bbbbbb;\n"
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
"\n"
"QSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-co"
                        "lor: #cccccc;\n"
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
"    border: 1px solid #121212;\n"
"	border-right: 1px solid #121212;\n"
"	border-radius: 0px;\n"
"	alternate-background-color: #bbbbbb;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"	background-color: #f0eeee;\n"
"	border: 1px solid #121212;\n"
"	border-top"
                        ": 0px solid #121212;\n"
"	border-left: 0px solid #121212;\n"
"	border-right: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.gridLayout_2 = QGridLayout(dashboard)
        self.gridLayout_2.setSpacing(6)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.contenedor = QWidget(dashboard)
        self.contenedor.setObjectName(u"contenedor")
        self.contenedor.setStyleSheet(u"QLabel {\n"
"	color: #f0eeee;\n"
"	font-size: 48px;\n"
"	font-weight: bold;\n"
"	margin-top: 5px;\n"
"}")
        self.gridLayout = QGridLayout(self.contenedor)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_3, 1, 0, 1, 1)

        self.titulo = QLabel(self.contenedor)
        self.titulo.setObjectName(u"titulo")
        self.titulo.setStyleSheet(u"QLabel {\n"
"	color: #1f1f1f;\n"
"}")

        self.gridLayout.addWidget(self.titulo, 0, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer, 3, 0, 1, 1)

        self.contenedor_informacion = QHBoxLayout()
        self.contenedor_informacion.setObjectName(u"contenedor_informacion")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.contenedor_informacion.addItem(self.horizontalSpacer)

        self.contenedor_mantenimiento = QWidget(self.contenedor)
        self.contenedor_mantenimiento.setObjectName(u"contenedor_mantenimiento")
        self.contenedor_mantenimiento.setMinimumSize(QSize(125, 125))
        self.contenedor_mantenimiento.setMaximumSize(QSize(150, 150))
        self.contenedor_mantenimiento.setStyleSheet(u"QWidget {\n"
"	background-color: #298b51;\n"
"	border-radius: 15px;\n"
"}")
        self.verticalLayout = QVBoxLayout(self.contenedor_mantenimiento)
        self.verticalLayout.setSpacing(6)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_13 = QLabel(self.contenedor_mantenimiento)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMaximumSize(QSize(48, 48))
        self.label_13.setPixmap(QPixmap(u":/icons/limpieza.png"))
        self.label_13.setScaledContents(True)

        self.verticalLayout.addWidget(self.label_13, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.label_2 = QLabel(self.contenedor_mantenimiento)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(16777215, 50))
        self.label_2.setStyleSheet(u"font-size: 16px;\n"
"font-weight: normal;")

        self.verticalLayout.addWidget(self.label_2, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignBottom)

        self.lbl_mantenimiento = QLabel(self.contenedor_mantenimiento)
        self.lbl_mantenimiento.setObjectName(u"lbl_mantenimiento")
        self.lbl_mantenimiento.setStyleSheet(u"")

        self.verticalLayout.addWidget(self.lbl_mantenimiento, 0, Qt.AlignmentFlag.AlignHCenter)


        self.contenedor_informacion.addWidget(self.contenedor_mantenimiento)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.contenedor_informacion.addItem(self.horizontalSpacer_3)

        self.widget_7 = QWidget(self.contenedor)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setMinimumSize(QSize(125, 125))
        self.widget_7.setMaximumSize(QSize(150, 150))
        self.widget_7.setStyleSheet(u"QWidget {\n"
"	background-color: rgb(192, 28, 40);\n"
"	border-radius: 15px;\n"
"}")
        self.verticalLayout_7 = QVBoxLayout(self.widget_7)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.label_20 = QLabel(self.widget_7)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMaximumSize(QSize(48, 48))
        self.label_20.setPixmap(QPixmap(u":/icons/ocupado.png"))
        self.label_20.setScaledContents(True)

        self.verticalLayout_7.addWidget(self.label_20, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_10 = QLabel(self.widget_7)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMaximumSize(QSize(16777215, 50))
        self.label_10.setStyleSheet(u"font-size: 16px;\n"
"font-weight: normal;")

        self.verticalLayout_7.addWidget(self.label_10, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignBottom)

        self.lbl_ocupada = QLabel(self.widget_7)
        self.lbl_ocupada.setObjectName(u"lbl_ocupada")
        self.lbl_ocupada.setStyleSheet(u"")

        self.verticalLayout_7.addWidget(self.lbl_ocupada, 0, Qt.AlignmentFlag.AlignHCenter)


        self.contenedor_informacion.addWidget(self.widget_7)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.contenedor_informacion.addItem(self.horizontalSpacer_4)

        self.widget_5 = QWidget(self.contenedor)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setMinimumSize(QSize(125, 125))
        self.widget_5.setMaximumSize(QSize(150, 150))
        self.widget_5.setStyleSheet(u"QWidget {\n"
"	background-color: rgb(192, 97, 203);\n"
"	border-radius: 15px;\n"
"}")
        self.verticalLayout_8 = QVBoxLayout(self.widget_5)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_21 = QLabel(self.widget_5)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMaximumSize(QSize(48, 48))
        self.label_21.setPixmap(QPixmap(u":/icons/calendario.png"))
        self.label_21.setScaledContents(True)

        self.verticalLayout_8.addWidget(self.label_21, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_8 = QLabel(self.widget_5)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMaximumSize(QSize(16777215, 50))
        self.label_8.setStyleSheet(u"font-size: 16px;\n"
"font-weight: normal;")

        self.verticalLayout_8.addWidget(self.label_8, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.lbl_reservada = QLabel(self.widget_5)
        self.lbl_reservada.setObjectName(u"lbl_reservada")
        self.lbl_reservada.setStyleSheet(u"")

        self.verticalLayout_8.addWidget(self.lbl_reservada, 0, Qt.AlignmentFlag.AlignHCenter)


        self.contenedor_informacion.addWidget(self.widget_5)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.contenedor_informacion.addItem(self.horizontalSpacer_5)

        self.widget_6 = QWidget(self.contenedor)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setMinimumSize(QSize(125, 125))
        self.widget_6.setMaximumSize(QSize(150, 150))
        self.widget_6.setBaseSize(QSize(0, 0))
        self.widget_6.setStyleSheet(u"QWidget {\n"
"	background-color: rgb(28, 113, 216);\n"
"	border-radius: 15px;\n"
"}")
        self.verticalLayout_6 = QVBoxLayout(self.widget_6)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_19 = QLabel(self.widget_6)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setMaximumSize(QSize(48, 48))
        self.label_19.setPixmap(QPixmap(u":/icons/disponible.png"))
        self.label_19.setScaledContents(True)

        self.verticalLayout_6.addWidget(self.label_19, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_6 = QLabel(self.widget_6)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(16777215, 50))
        self.label_6.setStyleSheet(u"font-size: 16px;\n"
"font-weight: normal;")

        self.verticalLayout_6.addWidget(self.label_6, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.lbl_disponible = QLabel(self.widget_6)
        self.lbl_disponible.setObjectName(u"lbl_disponible")
        self.lbl_disponible.setStyleSheet(u"")

        self.verticalLayout_6.addWidget(self.lbl_disponible, 0, Qt.AlignmentFlag.AlignHCenter)


        self.contenedor_informacion.addWidget(self.widget_6)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.contenedor_informacion.addItem(self.horizontalSpacer_2)


        self.gridLayout.addLayout(self.contenedor_informacion, 2, 0, 1, 1)


        self.gridLayout_2.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(dashboard)

        QMetaObject.connectSlotsByName(dashboard)
    # setupUi

    def retranslateUi(self, dashboard):
        dashboard.setWindowTitle(QCoreApplication.translate("dashboard", u"Form", None))
        self.titulo.setText(QCoreApplication.translate("dashboard", u"Bienvenido", None))
        self.label_13.setText("")
        self.label_2.setText(QCoreApplication.translate("dashboard", u"Habitaciones en\n"
"mantenimiento", None))
        self.lbl_mantenimiento.setText(QCoreApplication.translate("dashboard", u"2", None))
        self.label_20.setText("")
        self.label_10.setText(QCoreApplication.translate("dashboard", u"Habitaciones\n"
"Ocupadas", None))
        self.lbl_ocupada.setText(QCoreApplication.translate("dashboard", u"1", None))
        self.label_21.setText("")
        self.label_8.setText(QCoreApplication.translate("dashboard", u"Habitaciones\n"
"Reservadas", None))
        self.lbl_reservada.setText(QCoreApplication.translate("dashboard", u"6", None))
        self.label_19.setText("")
        self.label_6.setText(QCoreApplication.translate("dashboard", u"Habitaciones\n"
"Disponibles", None))
        self.lbl_disponible.setText(QCoreApplication.translate("dashboard", u"10", None))
    # retranslateUi

