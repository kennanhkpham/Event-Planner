from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class OrganizationMember(Base):
    __tablename__ = "member"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    organization_id = Column(Integer, ForeignKey("organization.id"), nullable=False)
    role = Column(String, default="member")

    user = relationship("User", back_populates="organization")
    organization = relationship("Organization", back_populates="members")
