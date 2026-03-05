import stripe
import os
from dotenv import load_dotenv

load_dotenv()

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

class StripeGate:
    def __init__(self):
        self.tiers = {
            "free": {"price": 0, "competitors": 3},
            "solo": {"price": 29, "competitors": 10},
            "team": {"price": 99, "competitors": "unlimited"}
        }
    
    async def process_subscription(self, tier):
        if tier not in self.tiers:
            raise ValueError("Invalid tier")
        
        # Create checkout session
        try:
            session = stripe.checkout.Session.create(
                payment_method_types=["card"],
                line_items=[{
                    "price_data": {
                        "currency": "usd",
                        "product_data": {
                            "name": f"Git.Intelli {tier.title()}"
                        },
                        "unit_amount": int(self.tiers[tier]["price"] * 100)
                    },
                    "quantity": 1
                }],
                mode="subscription",
                success_url="https://git.intelli/app/success?session_id={CHECKOUT_SESSION_ID}",
                cancel_url="https://git.intelli/app/cancel"
            )
            
            return {
                "url": session.url,
                "tier": tier
            }
        except Exception as e:
            raise Exception(f"Stripe error: {str(e)}")