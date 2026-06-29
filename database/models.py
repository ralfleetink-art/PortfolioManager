from sqlalchemy import Boolean, Column, Date, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from database.database import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    active = Column(Boolean, nullable=False, default=True)


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    wallet_type = Column(String, nullable=False)
    description = Column(Text)
    active = Column(Boolean, nullable=False, default=True)


class Platform(Base):
    __tablename__ = "platforms"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    active = Column(Boolean, nullable=False, default=True)


class Partner(Base):
    __tablename__ = "partners"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    active = Column(Boolean, nullable=False, default=True)


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    partner_id = Column(Integer, ForeignKey("partners.id"))
    platform_id = Column(Integer, ForeignKey("platforms.id"))

    termination_parameter = Column(String, nullable=False)
    yield_parameter = Column(String, nullable=False)

    description = Column(Text)
    active = Column(Boolean, nullable=False, default=True)

    partner = relationship("Partner")
    platform = relationship("Platform")


class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True)
    number = Column(String, unique=True, nullable=False)

    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date)

    initial_amount = Column(Float, nullable=False)
    status = Column(String, nullable=False, default="Aktiv")
    note = Column(Text)

    product = relationship("Product")
    asset = relationship("Asset")


class WalletMovement(Base):
    __tablename__ = "wallet_movements"

    id = Column(Integer, primary_key=True)

    wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)

    date = Column(Date, nullable=False)
    movement_type = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    note = Column(Text)

    wallet = relationship("Wallet")
    asset = relationship("Asset")


class ContractMovement(Base):
    __tablename__ = "contract_movements"

    id = Column(Integer, primary_key=True)

    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    wallet_movement_id = Column(Integer, ForeignKey("wallet_movements.id"))

    date = Column(Date, nullable=False)
    movement_type = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    note = Column(Text)

    contract = relationship("Contract")
    wallet_movement = relationship("WalletMovement")