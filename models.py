from sqlalchemy import create_engine, Column, String, Integer, Float, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base

# Conexão do seu banco
db = create_engine("sqlite:///banco.db")

# Base do Banco de Dados
Base = declarative_base()

# CLASSES / TABELAS DO BANCO
# Usuário
class Usuario(Base): 
    # Definindo o nome da tabela
    __tablename__ = "usuarios"
    # Definindo os campos da tabela
    id = Column("id_usuario", Integer, primary_key=True, autoincrement=True)
    nome = Column("nm_usuario", String)
    email = Column("ds_email", String, nullable=False)
    senha = Column("ds_senha", String, nullable=False)
    ativo = Column("bt_ativo", Boolean)
    admin = Column("bt_admin", Boolean, default=False)
    # Informações que serão passadas na criação de um novo usuário
    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

# ItensPedido
class ItemPedido(Base):
    __tablename__ = "itens_pedido"

    id = Column("id_item", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("qtd_itens", Integer)
    sabor = Column("ds_sabor", String)
    tamanho = Column("ds_tamanho", String)
    preco_unitario = Column("vl_unitario", Float)
    pedido = Column("id_pedido", ForeignKey("pedidos.id_pedido"))

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor 
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario 
        self.pedido = pedido

# Pedido
class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column("id_pedido", Integer, primary_key=True, autoincrement=True)
    status = Column("ds_status", String) # PENDENTE, CANCELADO, FINALIZADO
    usuario = Column("id_usuario", ForeignKey("usuarios.id_usuario"))
    preco = Column("vl_preco", Float)

    def __init__ (self, usuario, status="PENDENTE", preco=0):
        self.usuario = usuario
        self.status = status
        self.preco = preco

# Executa a criação dos metadados do seu banco (cria efetivamente o banco de dados)
