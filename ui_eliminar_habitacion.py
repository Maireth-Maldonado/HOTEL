# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'eliminar_habitacionAAZkVm.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import icons_rc

class Ui_eliminar_habitacion(object):
    def setupUi(self, eliminar_habitacion):
        if not eliminar_habitacion.objectName():
            eliminar_habitacion.setObjectName(u"eliminar_habitacion")
        eliminar_habitacion.resize(454, 471)
        eliminar_habitacion.setStyleSheet(u"QWidget {\n"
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
"Q"
                        "SpinBox::up-button {\n"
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
"Q"
                        "HeaderView::section {\n"
"	background-color: #f0eeee;\n"
"	border: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.centralwidget = QWidget(eliminar_habitacion)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lbl_titulo = QLabel(self.widget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.lbl_codigo = QLabel(self.widget)
        self.lbl_codigo.setObjectName(u"lbl_codigo")
        self.lbl_codigo.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_9.addWidget(self.lbl_codigo)

        self.buscar_codigo = QLineEdit(self.widget)
        self.buscar_codigo.setObjectName(u"buscar_codigo")

        self.horizontalLayout_9.addWidget(self.buscar_codigo)

        self.pb_buscar_codigo = QPushButton(self.widget)
        self.pb_buscar_codigo.setObjectName(u"pb_buscar_codigo")

        self.horizontalLayout_9.addWidget(self.pb_buscar_codigo, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout.addLayout(self.horizontalLayout_9)

        self.Minecraft = QGridLayout()
        self.Minecraft.setObjectName(u"Minecraft")
        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.Minecraft.addItem(self.verticalSpacer_2, 3, 2, 1, 1)

        self.Roblox = QLabel(self.widget)
        self.Roblox.setObjectName(u"Roblox")

        self.Minecraft.addWidget(self.Roblox, 0, 0, 1, 1)

        self.lbl_desc = QLabel(self.widget)
        self.lbl_desc.setObjectName(u"lbl_desc")
        self.lbl_desc.setWordWrap(False)

        self.Minecraft.addWidget(self.lbl_desc, 8, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.Minecraft.addItem(self.verticalSpacer, 1, 2, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Minecraft.addItem(self.horizontalSpacer, 9, 2, 1, 1)

        self.lbl_precio = QLabel(self.widget)
        self.lbl_precio.setObjectName(u"lbl_precio")

        self.Minecraft.addWidget(self.lbl_precio, 4, 0, 1, 1)

        self.lbl_capacidad = QLabel(self.widget)
        self.lbl_capacidad.setObjectName(u"lbl_capacidad")

        self.Minecraft.addWidget(self.lbl_capacidad, 2, 0, 1, 1)

        self.lbl_tipo = QLabel(self.widget)
        self.lbl_tipo.setObjectName(u"lbl_tipo")

        self.Minecraft.addWidget(self.lbl_tipo, 6, 0, 1, 1)

        self.eliminar_desc = QLabel(self.widget)
        self.eliminar_desc.setObjectName(u"eliminar_desc")

        self.Minecraft.addWidget(self.eliminar_desc, 8, 2, 1, 1)

        self.eliminar_tipo = QLabel(self.widget)
        self.eliminar_tipo.setObjectName(u"eliminar_tipo")

        self.Minecraft.addWidget(self.eliminar_tipo, 6, 2, 1, 1)

        self.eliminar_capacidad = QLabel(self.widget)
        self.eliminar_capacidad.setObjectName(u"eliminar_capacidad")

        self.Minecraft.addWidget(self.eliminar_capacidad, 2, 2, 1, 1)

        self.IdleSlayer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.Minecraft.addItem(self.IdleSlayer, 7, 2, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.Minecraft.addItem(self.verticalSpacer_4, 5, 2, 1, 1)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.Minecraft.addItem(self.verticalSpacer_6, 9, 1, 1, 1)

        self.eliminar_precio = QLabel(self.widget)
        self.eliminar_precio.setObjectName(u"eliminar_precio")

        self.Minecraft.addWidget(self.eliminar_precio, 4, 2, 1, 1)

        self.eliminar_estado = QLabel(self.widget)
        self.eliminar_estado.setObjectName(u"eliminar_estado")

        self.Minecraft.addWidget(self.eliminar_estado, 0, 2, 1, 1)


        self.verticalLayout.addLayout(self.Minecraft)

        self.pb_eliminar = QPushButton(self.widget)
        self.pb_eliminar.setObjectName(u"pb_eliminar")
        icon = QIcon()
        icon.addFile(u":/icons/eliminarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.verticalLayout.addWidget(self.pb_eliminar, 0, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        eliminar_habitacion.setCentralWidget(self.centralwidget)

        self.retranslateUi(eliminar_habitacion)

        QMetaObject.connectSlotsByName(eliminar_habitacion)
    # setupUi

    def retranslateUi(self, eliminar_habitacion):
        eliminar_habitacion.setWindowTitle(QCoreApplication.translate("eliminar_habitacion", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("eliminar_habitacion", u"Eliminar Habitacion", None))
        self.lbl_codigo.setText(QCoreApplication.translate("eliminar_habitacion", u"Buscar por Codigo", None))
        self.pb_buscar_codigo.setText(QCoreApplication.translate("eliminar_habitacion", u"Buscar", None))
        self.Roblox.setText(QCoreApplication.translate("eliminar_habitacion", u"Estado", None))
        self.lbl_desc.setText(QCoreApplication.translate("eliminar_habitacion", u"Descripcion", None))
        self.lbl_precio.setText(QCoreApplication.translate("eliminar_habitacion", u"Precio X Dia", None))
        self.lbl_capacidad.setText(QCoreApplication.translate("eliminar_habitacion", u"Capacidad", None))
        self.lbl_tipo.setText(QCoreApplication.translate("eliminar_habitacion", u"Tipo", None))
        self.eliminar_desc.setText("")
        self.eliminar_tipo.setText("")
        self.eliminar_capacidad.setText("")
        self.eliminar_precio.setText("")
        self.eliminar_estado.setText("")
        self.pb_eliminar.setText(QCoreApplication.translate("eliminar_habitacion", u" Eliminar", None))
    # retranslateUi

