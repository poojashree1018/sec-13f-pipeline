from sqlalchemy import (
    Column,
    Integer,
    String,
    BigInteger,
    ForeignKey,
    Float,
    UniqueConstraint
)

from sqlalchemy.orm import relationship

from db import Base


class Fund(Base):

    __tablename__ = "funds"

    cik = Column(String, primary_key=True)

    name = Column(String)

    last_filing_date = Column(String)

    holdings = relationship("Holding", back_populates="fund")


class Holding(Base):

    __tablename__ = "holdings"

    id = Column(Integer, primary_key=True, index=True)

    fund_cik = Column(String, ForeignKey("funds.cik"))

    ticker = Column(String)

    cusip = Column(String)

    company_name = Column(String)

    shares = Column(BigInteger)

    market_value_usd = Column(BigInteger)

    pct_of_portfolio = Column(Float)

    period_of_report = Column(String)

    fund = relationship("Fund", back_populates="holdings")

    __table_args__ = (
        UniqueConstraint(
            "fund_cik",
            "cusip",
            "period_of_report",
            name="unique_holding"
        ),
    )