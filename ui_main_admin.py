# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_adminNIBjSE.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_main_admin(object):
    def setupUi(self, main_admin):
        if not main_admin.objectName():
            main_admin.setObjectName(u"main_admin")
        main_admin.resize(800, 600)
        main_admin.setMinimumSize(QSize(800, 600))
        main_admin.setStyleSheet(u"QWidget {\n"
"	background-color: #dadada;\n"
"	color: white;\n"
"}")
        self.widget_central = QWidget(main_admin)
        self.widget_central.setObjectName(u"widget_central")
        self.gridLayout_2 = QGridLayout(self.widget_central)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(9, -1, -1, -1)
        self.contenedor = QWidget(self.widget_central)
        self.contenedor.setObjectName(u"contenedor")
        self.contenedor.setStyleSheet(u"")
        self.gridLayout = QGridLayout(self.contenedor)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.pb_contenedor = QWidget(self.contenedor)
        self.pb_contenedor.setObjectName(u"pb_contenedor")
        self.pb_contenedor.setStyleSheet(u"QWidget {\n"
"	background-color: #1f1f1f;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QLabel {\n"
"	margin: 5px;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: transparent;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 0px 10px 0px 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #2a2a2a;\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"	background-color: #2a2a2a;\n"
"}")
        self.verticalLayout_2 = QVBoxLayout(self.pb_contenedor)
        self.verticalLayout_2.setSpacing(6)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 9, 0, 0)
        self.pb_desplegable = QPushButton(self.pb_contenedor)
        self.pb_desplegable.setObjectName(u"pb_desplegable")
        self.pb_desplegable.setStyleSheet(u"")
        icon = QIcon()
        icon.addFile(u":/icons/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_desplegable.setIcon(icon)
        self.pb_desplegable.setIconSize(QSize(24, 24))
        self.pb_desplegable.setCheckable(True)
        self.pb_desplegable.setChecked(False)
        self.pb_desplegable.setAutoExclusive(False)

        self.verticalLayout_2.addWidget(self.pb_desplegable)

        self.logo = QLabel(self.pb_contenedor)
        self.logo.setObjectName(u"logo")
        self.logo.setMaximumSize(QSize(219, 135))
        self.logo.setPixmap(QPixmap(u":/icons/hotel-final-4.png"))
        self.logo.setScaledContents(False)
        self.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.logo)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_4)

        self.pb_dashboard = QPushButton(self.pb_contenedor)
        self.pb_dashboard.setObjectName(u"pb_dashboard")
        self.pb_dashboard.setEnabled(True)
        icon1 = QIcon()
        icon1.addFile(u":/icons/inicio.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_dashboard.setIcon(icon1)
        self.pb_dashboard.setIconSize(QSize(24, 24))
        self.pb_dashboard.setCheckable(True)
        self.pb_dashboard.setChecked(True)
        self.pb_dashboard.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.pb_dashboard, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.pb_check_in = QPushButton(self.pb_contenedor)
        self.pb_check_in.setObjectName(u"pb_check_in")
        self.pb_check_in.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pb_check_in.setAutoFillBackground(False)
        icon2 = QIcon()
        icon2.addFile(u":/icons/llave-habitacion.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_check_in.setIcon(icon2)
        self.pb_check_in.setIconSize(QSize(24, 24))
        self.pb_check_in.setCheckable(True)
        self.pb_check_in.setChecked(False)
        self.pb_check_in.setAutoExclusive(True)
        self.pb_check_in.setAutoDefault(False)
        self.pb_check_in.setFlat(False)

        self.verticalLayout_2.addWidget(self.pb_check_in, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_10)

        self.pb_check_out = QPushButton(self.pb_contenedor)
        self.pb_check_out.setObjectName(u"pb_check_out")
        self.pb_check_out.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pb_check_out.setAutoFillBackground(False)
        icon3 = QIcon()
        icon3.addFile(u":/icons/reserva.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_check_out.setIcon(icon3)
        self.pb_check_out.setIconSize(QSize(24, 24))
        self.pb_check_out.setCheckable(True)
        self.pb_check_out.setChecked(False)
        self.pb_check_out.setAutoExclusive(True)
        self.pb_check_out.setAutoDefault(False)
        self.pb_check_out.setFlat(False)

        self.verticalLayout_2.addWidget(self.pb_check_out, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)

        self.btn_hospedar = QPushButton(self.pb_contenedor)
        self.btn_hospedar.setObjectName(u"btn_hospedar")
        self.btn_hospedar.setMaximumSize(QSize(1, 1))
        icon4 = QIcon()
        icon4.addFile(u"app/static/hospedaje.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_hospedar.setIcon(icon4)
        self.btn_hospedar.setIconSize(QSize(24, 24))
        self.btn_hospedar.setCheckable(True)
        self.btn_hospedar.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.btn_hospedar, 0, Qt.AlignmentFlag.AlignLeft)

        self.btn_habitaciones = QPushButton(self.pb_contenedor)
        self.btn_habitaciones.setObjectName(u"btn_habitaciones")
        icon5 = QIcon()
        icon5.addFile(u":/icons/habitacion.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_habitaciones.setIcon(icon5)
        self.btn_habitaciones.setIconSize(QSize(24, 24))
        self.btn_habitaciones.setCheckable(True)
        self.btn_habitaciones.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.btn_habitaciones, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_6)

        self.btn_huespedes = QPushButton(self.pb_contenedor)
        self.btn_huespedes.setObjectName(u"btn_huespedes")
        icon6 = QIcon()
        icon6.addFile(u":/icons/huesped.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_huespedes.setIcon(icon6)
        self.btn_huespedes.setIconSize(QSize(24, 24))
        self.btn_huespedes.setCheckable(True)
        self.btn_huespedes.setChecked(False)
        self.btn_huespedes.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.btn_huespedes, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_7)

        self.pb_usuarios = QPushButton(self.pb_contenedor)
        self.pb_usuarios.setObjectName(u"pb_usuarios")
        self.pb_usuarios.setEnabled(True)
        icon7 = QIcon()
        icon7.addFile(u":/icons/usuario_logo2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_usuarios.setIcon(icon7)
        self.pb_usuarios.setIconSize(QSize(24, 24))
        self.pb_usuarios.setCheckable(True)
        self.pb_usuarios.setChecked(False)
        self.pb_usuarios.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.pb_usuarios, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.btn_cerrarSesion = QPushButton(self.pb_contenedor)
        self.btn_cerrarSesion.setObjectName(u"btn_cerrarSesion")
        icon8 = QIcon()
        icon8.addFile(u":/icons/sesion.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_cerrarSesion.setIcon(icon8)
        self.btn_cerrarSesion.setIconSize(QSize(24, 24))
        self.btn_cerrarSesion.setCheckable(False)
        self.btn_cerrarSesion.setChecked(False)
        self.btn_cerrarSesion.setAutoExclusive(False)

        self.verticalLayout_2.addWidget(self.btn_cerrarSesion, 0, Qt.AlignmentFlag.AlignLeft)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_5)


        self.gridLayout.addWidget(self.pb_contenedor, 0, 1, 1, 1)

        self.pb_contenedor_2 = QWidget(self.contenedor)
        self.pb_contenedor_2.setObjectName(u"pb_contenedor_2")
        self.pb_contenedor_2.setMinimumSize(QSize(0, 0))
        self.pb_contenedor_2.setStyleSheet(u"QWidget {\n"
"	background-color: #1f1f1f;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QLabel {\n"
"	margin: 5px;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: transparent;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 0px 10px 0px 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #2a2a2a;\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"	background-color: #2a2a2a;\n"
"}")
        self.verticalLayout_10 = QVBoxLayout(self.pb_contenedor_2)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 9, 0, 0)
        self.pb_desplegable_2 = QPushButton(self.pb_contenedor_2)
        self.pb_desplegable_2.setObjectName(u"pb_desplegable_2")
        icon9 = QIcon()
        icon9.addFile(u"app/static/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_desplegable_2.setIcon(icon9)
        self.pb_desplegable_2.setIconSize(QSize(24, 24))
        self.pb_desplegable_2.setCheckable(True)
        self.pb_desplegable_2.setChecked(False)
        self.pb_desplegable_2.setAutoExclusive(False)

        self.verticalLayout_10.addWidget(self.pb_desplegable_2)

        self.logo_2 = QLabel(self.pb_contenedor_2)
        self.logo_2.setObjectName(u"logo_2")
        self.logo_2.setMinimumSize(QSize(0, 0))
        self.logo_2.setMaximumSize(QSize(81, 110))
        self.logo_2.setPixmap(QPixmap(u"app/static/hotel-final-7.png"))
        self.logo_2.setScaledContents(True)
        self.logo_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_10.addWidget(self.logo_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_25 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_25)

        self.pb_dashboard_2 = QPushButton(self.pb_contenedor_2)
        self.pb_dashboard_2.setObjectName(u"pb_dashboard_2")
        icon10 = QIcon()
        icon10.addFile(u"app/static/inicio.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_dashboard_2.setIcon(icon10)
        self.pb_dashboard_2.setIconSize(QSize(24, 24))
        self.pb_dashboard_2.setCheckable(True)
        self.pb_dashboard_2.setChecked(True)
        self.pb_dashboard_2.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.pb_dashboard_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_26 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_26)

        self.pb_check_in_2 = QPushButton(self.pb_contenedor_2)
        self.pb_check_in_2.setObjectName(u"pb_check_in_2")
        self.pb_check_in_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pb_check_in_2.setIcon(icon2)
        self.pb_check_in_2.setIconSize(QSize(24, 24))
        self.pb_check_in_2.setCheckable(True)
        self.pb_check_in_2.setChecked(False)
        self.pb_check_in_2.setAutoExclusive(True)
        self.pb_check_in_2.setAutoDefault(False)
        self.pb_check_in_2.setFlat(False)

        self.verticalLayout_10.addWidget(self.pb_check_in_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_9)

        self.pb_check_out_2 = QPushButton(self.pb_contenedor_2)
        self.pb_check_out_2.setObjectName(u"pb_check_out_2")
        self.pb_check_out_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        icon11 = QIcon()
        icon11.addFile(u"app/static/reserva.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_check_out_2.setIcon(icon11)
        self.pb_check_out_2.setIconSize(QSize(24, 24))
        self.pb_check_out_2.setCheckable(True)
        self.pb_check_out_2.setChecked(False)
        self.pb_check_out_2.setAutoExclusive(True)
        self.pb_check_out_2.setAutoDefault(False)
        self.pb_check_out_2.setFlat(False)

        self.verticalLayout_10.addWidget(self.pb_check_out_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_27 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_27)

        self.btn_hospedar_2 = QPushButton(self.pb_contenedor_2)
        self.btn_hospedar_2.setObjectName(u"btn_hospedar_2")
        self.btn_hospedar_2.setMaximumSize(QSize(1, 1))
        self.btn_hospedar_2.setIcon(icon4)
        self.btn_hospedar_2.setIconSize(QSize(24, 24))
        self.btn_hospedar_2.setCheckable(True)
        self.btn_hospedar_2.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.btn_hospedar_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.btn_habitaciones_2 = QPushButton(self.pb_contenedor_2)
        self.btn_habitaciones_2.setObjectName(u"btn_habitaciones_2")
        icon12 = QIcon()
        icon12.addFile(u"app/static/habitacion.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_habitaciones_2.setIcon(icon12)
        self.btn_habitaciones_2.setIconSize(QSize(24, 24))
        self.btn_habitaciones_2.setCheckable(True)
        self.btn_habitaciones_2.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.btn_habitaciones_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_29 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_29)

        self.btn_huespedes_2 = QPushButton(self.pb_contenedor_2)
        self.btn_huespedes_2.setObjectName(u"btn_huespedes_2")
        icon13 = QIcon()
        icon13.addFile(u"app/static/huesped.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_huespedes_2.setIcon(icon13)
        self.btn_huespedes_2.setIconSize(QSize(24, 24))
        self.btn_huespedes_2.setCheckable(True)
        self.btn_huespedes_2.setChecked(False)
        self.btn_huespedes_2.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.btn_huespedes_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_30 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_30)

        self.pb_usuarios_2 = QPushButton(self.pb_contenedor_2)
        self.pb_usuarios_2.setObjectName(u"pb_usuarios_2")
        self.pb_usuarios_2.setEnabled(True)
        self.pb_usuarios_2.setIcon(icon7)
        self.pb_usuarios_2.setIconSize(QSize(24, 24))
        self.pb_usuarios_2.setCheckable(True)
        self.pb_usuarios_2.setChecked(False)
        self.pb_usuarios_2.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.pb_usuarios_2)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_8)

        self.btn_cerrarSesion_2 = QPushButton(self.pb_contenedor_2)
        self.btn_cerrarSesion_2.setObjectName(u"btn_cerrarSesion_2")
        icon14 = QIcon()
        icon14.addFile(u"app/static/sesion.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_cerrarSesion_2.setIcon(icon14)
        self.btn_cerrarSesion_2.setIconSize(QSize(24, 24))
        self.btn_cerrarSesion_2.setCheckable(False)
        self.btn_cerrarSesion_2.setAutoExclusive(False)

        self.verticalLayout_10.addWidget(self.btn_cerrarSesion_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalSpacer_31 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_31)


        self.gridLayout.addWidget(self.pb_contenedor_2, 0, 0, 1, 1)

        self.contenedor_paginas = QStackedWidget(self.contenedor)
        self.contenedor_paginas.setObjectName(u"contenedor_paginas")
        self.contenedor_paginas.setStyleSheet(u"QLabel {\n"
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
"	background-color:"
                        "transparent\n"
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
"QDateEdit::down-button "
                        "{\n"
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
""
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
        self.pagina_dashboard = QWidget()
        self.pagina_dashboard.setObjectName(u"pagina_dashboard")
        self.pagina_dashboard.setStyleSheet(u"QLabel {\n"
"	color: #f0eeee;\n"
"	font-size: 48px;\n"
"	font-weight: bold;\n"
"	margin-top: 5px;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: #3f3f3f;\n"
"	border-radius: 0px;\n"
"	margin: 0px;\n"
"	padding: 5px;\n"
"}")
        self.verticalLayout = QVBoxLayout(self.pagina_dashboard)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.contenedor_dashboard = QWidget(self.pagina_dashboard)
        self.contenedor_dashboard.setObjectName(u"contenedor_dashboard")
        self.gridLayout_8 = QGridLayout(self.contenedor_dashboard)
        self.gridLayout_8.setSpacing(0)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.gridLayout_8.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout.addWidget(self.contenedor_dashboard)

        self.contenedor_paginas.addWidget(self.pagina_dashboard)
        self.pagina_check_in = QWidget()
        self.pagina_check_in.setObjectName(u"pagina_check_in")
        self.pagina_check_in.setStyleSheet(u"")
        self.verticalLayout_3 = QVBoxLayout(self.pagina_check_in)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.contenedor_check_in = QWidget(self.pagina_check_in)
        self.contenedor_check_in.setObjectName(u"contenedor_check_in")
        self.gridLayout_4 = QGridLayout(self.contenedor_check_in)
        self.gridLayout_4.setSpacing(0)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_4.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_3.addWidget(self.contenedor_check_in)

        self.contenedor_paginas.addWidget(self.pagina_check_in)
        self.pagina_check_out = QWidget()
        self.pagina_check_out.setObjectName(u"pagina_check_out")
        self.verticalLayout_11 = QVBoxLayout(self.pagina_check_out)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.contenedor_check_out = QWidget(self.pagina_check_out)
        self.contenedor_check_out.setObjectName(u"contenedor_check_out")
        self.gridLayout_9 = QGridLayout(self.contenedor_check_out)
        self.gridLayout_9.setSpacing(0)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.gridLayout_9.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_11.addWidget(self.contenedor_check_out)

        self.contenedor_paginas.addWidget(self.pagina_check_out)
        self.pagina_usuarios = QWidget()
        self.pagina_usuarios.setObjectName(u"pagina_usuarios")
        self.pagina_usuarios.setStyleSheet(u"")
        self.verticalLayout_5 = QVBoxLayout(self.pagina_usuarios)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.contenedor_usuarios = QWidget(self.pagina_usuarios)
        self.contenedor_usuarios.setObjectName(u"contenedor_usuarios")
        self.gridLayout_5 = QGridLayout(self.contenedor_usuarios)
        self.gridLayout_5.setSpacing(0)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_5.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_5.addWidget(self.contenedor_usuarios)

        self.contenedor_paginas.addWidget(self.pagina_usuarios)
        self.pagina_habitaciones = QWidget()
        self.pagina_habitaciones.setObjectName(u"pagina_habitaciones")
        self.verticalLayout_9 = QVBoxLayout(self.pagina_habitaciones)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.contenedor_habitacion = QWidget(self.pagina_habitaciones)
        self.contenedor_habitacion.setObjectName(u"contenedor_habitacion")
        self.contenedor_habitacion.setStyleSheet(u"/*QWidget {\n"
"	background-color: transparent;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: transparent;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #2a2a2a;\n"
"}\n"
"\n"
"*/")
        self.gridLayout_6 = QGridLayout(self.contenedor_habitacion)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_9.addWidget(self.contenedor_habitacion)

        self.contenedor_paginas.addWidget(self.pagina_habitaciones)
        self.pagina_huespedes = QWidget()
        self.pagina_huespedes.setObjectName(u"pagina_huespedes")
        self.pagina_huespedes.setStyleSheet(u"")
        self.verticalLayout_4 = QVBoxLayout(self.pagina_huespedes)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.contenedor_huesped = QWidget(self.pagina_huespedes)
        self.contenedor_huesped.setObjectName(u"contenedor_huesped")
        self.gridLayout_7 = QGridLayout(self.contenedor_huesped)
        self.gridLayout_7.setSpacing(0)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.gridLayout_7.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_4.addWidget(self.contenedor_huesped)

        self.contenedor_paginas.addWidget(self.pagina_huespedes)

        self.gridLayout.addWidget(self.contenedor_paginas, 0, 2, 1, 1)


        self.gridLayout_2.addWidget(self.contenedor, 0, 1, 1, 1)

        main_admin.setCentralWidget(self.widget_central)

        self.retranslateUi(main_admin)
        self.pb_desplegable.toggled.connect(self.pb_contenedor_2.setHidden)
        self.pb_desplegable.toggled.connect(self.pb_contenedor.setVisible)
        self.pb_dashboard_2.toggled.connect(self.pb_dashboard.setChecked)
        self.pb_check_in_2.toggled.connect(self.pb_check_in.setChecked)
        self.btn_hospedar_2.toggled.connect(self.btn_hospedar.setChecked)
        self.btn_habitaciones_2.toggled.connect(self.btn_habitaciones.setChecked)
        self.btn_huespedes_2.toggled.connect(self.btn_huespedes.setChecked)
        self.pb_dashboard.toggled.connect(self.pb_dashboard_2.setChecked)
        self.pb_check_in.toggled.connect(self.pb_check_in_2.setChecked)
        self.btn_hospedar.toggled.connect(self.btn_hospedar_2.setChecked)
        self.btn_habitaciones.toggled.connect(self.btn_habitaciones_2.setChecked)
        self.btn_huespedes.toggled.connect(self.btn_huespedes_2.setChecked)
        self.pb_desplegable_2.toggled.connect(self.pb_contenedor_2.setHidden)
        self.pb_desplegable_2.toggled.connect(self.pb_contenedor.setVisible)
        self.pb_desplegable_2.toggled.connect(self.pb_desplegable.setChecked)
        self.pb_desplegable.toggled.connect(self.pb_desplegable_2.setChecked)
        self.pb_usuarios_2.toggled.connect(self.pb_usuarios.setChecked)
        self.pb_usuarios.toggled.connect(self.pb_usuarios_2.setChecked)
        self.pb_check_out_2.toggled.connect(self.pb_check_out.setChecked)
        self.pb_check_out.toggled.connect(self.pb_check_out_2.setChecked)

        self.pb_check_in.setDefault(False)
        self.pb_check_out.setDefault(False)
        self.pb_check_in_2.setDefault(False)
        self.pb_check_out_2.setDefault(False)
        self.contenedor_paginas.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(main_admin)
    # setupUi

    def retranslateUi(self, main_admin):
        main_admin.setWindowTitle(QCoreApplication.translate("main_admin", u"MainWindow", None))
        self.pb_desplegable.setText("")
        self.logo.setText("")
        self.pb_dashboard.setText(QCoreApplication.translate("main_admin", u" Dashboard", None))
        self.pb_check_in.setText(QCoreApplication.translate("main_admin", u" Check-in", None))
        self.pb_check_out.setText(QCoreApplication.translate("main_admin", u" Check-out", None))
        self.btn_hospedar.setText(QCoreApplication.translate("main_admin", u" Hospedar", None))
        self.btn_habitaciones.setText(QCoreApplication.translate("main_admin", u" Habitaciones", None))
        self.btn_huespedes.setText(QCoreApplication.translate("main_admin", u" Hu\u00e9spedes", None))
        self.pb_usuarios.setText(QCoreApplication.translate("main_admin", u" Usuarios", None))
        self.btn_cerrarSesion.setText(QCoreApplication.translate("main_admin", u" Cerrar Sesi\u00f3n", None))
        self.pb_desplegable_2.setText("")
        self.logo_2.setText("")
        self.pb_dashboard_2.setText("")
        self.pb_check_in_2.setText("")
        self.pb_check_out_2.setText("")
        self.btn_hospedar_2.setText("")
        self.btn_habitaciones_2.setText("")
        self.btn_huespedes_2.setText("")
        self.pb_usuarios_2.setText("")
        self.btn_cerrarSesion_2.setText("")
    # retranslateUi

