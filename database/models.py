from sqlalchemy import Boolean, Column, Date, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship

from database.database import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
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


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    wallet_type = Column(String, nullable=False)

    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    platform_id = Column(Integer, ForeignKey("platforms.id"))

    description = Column(Text)
    active = Column(Boolean, nullable=False, default=True)

    asset = relationship("Asset")
    platform = relationship("Platform")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    partner_id = Column(Integer, ForeignKey("partners.id"))
    platform_id = Column(Integer, ForeignKey("platforms.id"), nullable=False)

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

    start_date = Column(Date)
    end_date = Column(Date)

    status = Column(String, nullable=False, default="Wartend")
    note = Column(Text)

    product = relationship("Product")
    asset = relationship("Asset")


class WalletMovement(Base):
    __tablename__ = "wallet_movements"

    id = Column(Integer, primary_key=True)

    from_wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    to_wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)

    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    contract_id = Column(Integer, ForeignKey("contracts.id"))

    date = Column(Date, nullable=False)
    movement_type = Column(String, nullable=False)

    amount = Column(Numeric(20, 8), nullable=False)

    closes_contract = Column(Boolean, nullable=False, default=False)

    note = Column(Text)

    from_wallet = relationship("Wallet", foreign_keys=[from_wallet_id])
    to_wallet = relationship("Wallet", foreign_keys=[to_wallet_id])
    asset = relationship("Asset")
    contract = relationship("Contract")