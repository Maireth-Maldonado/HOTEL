# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_usuariosWauJOe.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_usuarios(object):
    def setupUi(self, usuarios):
        if not usuarios.objectName():
            usuarios.setObjectName(u"usuarios")
        usuarios.resize(626, 464)
        usuarios.setStyleSheet(u"QWidget {\n"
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
"QSpinBox::"
                        "up-button {\n"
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
"    border: 1px solid #121212;\n"
"	border-right: 1px solid #12"
                        "1212;\n"
"	border-radius: 0px;\n"
"	alternate-background-color: #bbbbbb;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"	background-color: #f0eeee;\n"
"	border: 1px solid #121212;\n"
"	border-top: 0px solid #121212;\n"
"	border-left: 0px solid #121212;\n"
"	border-right: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.gridLayout = QGridLayout(usuarios)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.contenedor = QWidget(usuarios)
        self.contenedor.setObjectName(u"contenedor")
        self.gridLayout_2 = QGridLayout(self.contenedor)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.contenedo_informacion = QWidget(self.contenedor)
        self.contenedo_informacion.setObjectName(u"contenedo_informacion")
        self.verticalLayout_2 = QVBoxLayout(self.contenedo_informacion)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lbl_titulo = QLabel(self.contenedo_informacion)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout.addWidget(self.lbl_titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.buscar_usuario = QLineEdit(self.contenedo_informacion)
        self.buscar_usuario.setObjectName(u"buscar_usuario")
        self.buscar_usuario.setMaximumSize(QSize(200, 16777215))

        self.verticalLayout.addWidget(self.buscar_usuario)

        self.pb_buscar_usuario = QPushButton(self.contenedo_informacion)
        self.pb_buscar_usuario.setObjectName(u"pb_buscar_usuario")
        self.pb_buscar_usuario.setMinimumSize(QSize(0, 0))
        self.pb_buscar_usuario.setMaximumSize(QSize(1, 1))
        self.pb_buscar_usuario.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.verticalLayout.addWidget(self.pb_buscar_usuario)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")

        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.tabla_usuarios = QTableWidget(self.contenedo_informacion)
        if (self.tabla_usuarios.columnCount() < 3):
            self.tabla_usuarios.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla_usuarios.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla_usuarios.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla_usuarios.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tabla_usuarios.setObjectName(u"tabla_usuarios")
        self.tabla_usuarios.setMaximumSize(QSize(16777215, 16777215))
        self.tabla_usuarios.setFrameShape(QFrame.Shape.StyledPanel)
        self.tabla_usuarios.setFrameShadow(QFrame.Shadow.Sunken)
        self.tabla_usuarios.setLineWidth(1)
        self.tabla_usuarios.setMidLineWidth(0)
        self.tabla_usuarios.setAutoScroll(True)
        self.tabla_usuarios.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_usuarios.setTabKeyNavigation(True)
        self.tabla_usuarios.setProperty(u"showDropIndicator", True)
        self.tabla_usuarios.setDragEnabled(False)
        self.tabla_usuarios.setDragDropOverwriteMode(True)
        self.tabla_usuarios.setAlternatingRowColors(True)
        self.tabla_usuarios.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.tabla_usuarios.setTextElideMode(Qt.TextElideMode.ElideRight)
        self.tabla_usuarios.setShowGrid(True)
        self.tabla_usuarios.setGridStyle(Qt.PenStyle.SolidLine)
        self.tabla_usuarios.setSortingEnabled(False)
        self.tabla_usuarios.setWordWrap(False)
        self.tabla_usuarios.setCornerButtonEnabled(False)
        self.tabla_usuarios.horizontalHeader().setVisible(True)
        self.tabla_usuarios.horizontalHeader().setCascadingSectionResizes(False)
        self.tabla_usuarios.horizontalHeader().setHighlightSections(True)
        self.tabla_usuarios.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_usuarios.horizontalHeader().setStretchLastSection(True)
        self.tabla_usuarios.verticalHeader().setVisible(False)
        self.tabla_usuarios.verticalHeader().setCascadingSectionResizes(False)
        self.tabla_usuarios.verticalHeader().setHighlightSections(True)
        self.tabla_usuarios.verticalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_usuarios.verticalHeader().setStretchLastSection(False)

        self.verticalLayout.addWidget(self.tabla_usuarios)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout_2.addWidget(self.contenedo_informacion, 0, 0, 1, 1)

        self.contenedor_botones = QWidget(self.contenedor)
        self.contenedor_botones.setObjectName(u"contenedor_botones")
        self.contenedor_botones.setMinimumSize(QSize(0, 0))
        self.contenedor_botones.setStyleSheet(u"QWidget {\n"
"	background-color: transparent;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #bbbbbb;\n"
"}")
        self.horizontalLayout = QHBoxLayout(self.contenedor_botones)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.pb_agregar = QPushButton(self.contenedor_botones)
        self.pb_agregar.setObjectName(u"pb_agregar")
        self.pb_agregar.setStyleSheet(u"QPushButton {\n"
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
"}")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_agregar.setIcon(icon)
        self.pb_agregar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_agregar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_editar = QPushButton(self.contenedor_botones)
        self.pb_editar.setObjectName(u"pb_editar")
        self.pb_editar.setStyleSheet(u"QPushButton {\n"
"	background-color: rgb(85, 85, 255);\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(55, 55, 205);\n"
"}\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_editar.setIcon(icon1)
        self.pb_editar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_editar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_eliminar = QPushButton(self.contenedor_botones)
        self.pb_eliminar.setObjectName(u"pb_eliminar")
        self.pb_eliminar.setStyleSheet(u"QPushButton {\n"
"	background-color: rgb(194, 0, 0);\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(144, 0, 0);\n"
"}\n"
"\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/icons/eliminarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon2)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_eliminar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_reporte = QPushButton(self.contenedor_botones)
        self.pb_reporte.setObjectName(u"pb_reporte")
        self.pb_reporte.setStyleSheet(u"QPushButton {\n"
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
"	background-color: rgb(208, 103, 16);;\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/icons/reporte.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_reporte.setIcon(icon3)
        self.pb_reporte.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_reporte)


        self.gridLayout_2.addWidget(self.contenedor_botones, 2, 0, 1, 1)

        self.pb_actualizar = QPushButton(self.contenedor)
        self.pb_actualizar.setObjectName(u"pb_actualizar")
        self.pb_actualizar.setMaximumSize(QSize(1, 1))
        self.pb_actualizar.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.gridLayout_2.addWidget(self.pb_actualizar, 1, 0, 1, 1)


        self.gridLayout.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(usuarios)

        QMetaObject.connectSlotsByName(usuarios)
    # setupUi

    def retranslateUi(self, usuarios):
        usuarios.setWindowTitle(QCoreApplication.translate("usuarios", u"Form", None))
        self.lbl_titulo.setText(QCoreApplication.translate("usuarios", u"Usuarios", None))
        self.buscar_usuario.setPlaceholderText(QCoreApplication.translate("usuarios", u"Buscar por usuario", None))
        self.pb_buscar_usuario.setText(QCoreApplication.translate("usuarios", u"Buscar", None))
        ___qtablewidgetitem = self.tabla_usuarios.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("usuarios", u"Usuario", None));
        ___qtablewidgetitem1 = self.tabla_usuarios.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("usuarios", u"Rol", None));
        ___qtablewidgetitem2 = self.tabla_usuarios.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("usuarios", u"Correo", None));
        self.pb_agregar.setText(QCoreApplication.translate("usuarios", u" A\u00f1adir", None))
        self.pb_editar.setText(QCoreApplication.translate("usuarios", u" Editar", None))
        self.pb_eliminar.setText(QCoreApplication.translate("usuarios", u" Eliminar", None))
        self.pb_reporte.setText(QCoreApplication.translate("usuarios", u" Generar Reporte", None))
        self.pb_actualizar.setText(QCoreApplication.translate("usuarios", u"PushButton", None))
    # retranslateUi

