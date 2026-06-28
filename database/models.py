from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text
from sqlalchemy.orm import relationship

from database.database import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)


class Platform(Base):
    __tablename__ = "platforms"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    website = Column(String)
    description = Column(Text)


class Partner(Base):
    __tablename__ = "partners"

    id = Column(Integer, primary_key=True)
    platform_id = Column(Integer, ForeignKey("platforms.id"))
    name = Column(String, nullable=False)
    contact = Column(String)
    description = Column(Text)

    platform = relationship("Platform")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    platform_id = Column(Integer, ForeignKey("platforms.id"), nullable=False)
    partner_id = Column(Integer, ForeignKey("partners.id"))

    name = Column(String, nullable=False)
    contract_type = Column(String, nullable=False)  # Laufzeit, Zielwert, Offen
    yield_type = Column(String, nullable=False)     # Festzins, Performance, Staking
    description = Column(Text)

    platform = relationship("Platform")
    partner = relationship("Partner")


class Investment(Base):
    __tablename__ = "investments"

    id = Column(Integer, primary_key=True)
    number = Column(String, unique=True, nullable=False)

    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)

    deposit_wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    payout_wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date)

    initial_amount = Column(Float, nullable=False)
    current_amount = Column(Float, nullable=False)

    status = Column(String, nullable=False, default="Aktiv")
    description = Column(Text)
    notes = Column(Text)

    product = relationship("Product")
    asset = relationship("Asset")
    deposit_wallet = relationship("Wallet", foreign_keys=[deposit_wallet_id])
    payout_wallet = relationship("Wallet", foreign_keys=[payout_wallet_id])


class InvestmentBooking(Base):
    __tablename__ = "investment_bookings"

    id = Column(Integer, primary_key=True)

    investment_id = Column(Integer, ForeignKey("investments.id"), nullable=False)
    date = Column(Date, nullable=False)

    booking_type = Column(String, nullable=False)  # Eröffnung, Gewinn, Abschluss
    amount = Column(Float, default=0)
    paid_out = Column(Float, default=0)
    reinvested = Column(Float, default=0)

    comment = Column(Text)

    investment = relationship("Investment")


class WalletBooking(Base):
    __tablename__ = "wallet_bookings"

    id = Column(Integer, primary_key=True)

    wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)

    date = Column(Date, nullable=False)
    booking_type = Column(String, nullable=False)  # Einzahlung, Auszahlung, Steuer, Privat, Gebühr, Sonstiges
    amount = Column(Float, nullable=False)
    comment = Column(Text)

    wallet = relationship("Wallet")
    asset = relationship("Asset")