"""
Synthetic labeled dataset of support tickets (subject + body) for
4 categories: Billing, Technical, HR, General.

In a real project you'd load this from a CSV export of your ticket
system. Here it's generated inline so the whole project runs
standalone with zero external files.
"""

TICKETS = [
    # ---------------- BILLING ----------------
    ("Invoice not received", "I haven't received my invoice for last month's subscription. Can you resend it to my billing email?", "Billing"),
    ("Overcharged on my card", "I was charged twice for the same plan this month. Please refund the duplicate charge to my credit card.", "Billing"),
    ("Update payment method", "I need to update my credit card on file because the old one expired. Where do I do this?", "Billing"),
    ("Subscription renewal question", "Will my subscription auto-renew next month, and can you tell me the exact renewal price?", "Billing"),
    ("Refund request", "I cancelled my plan last week but I still see a charge on my statement. I would like a refund please.", "Billing"),
    ("Wrong amount charged", "The amount charged does not match the price shown on the pricing page. Please explain the discrepancy.", "Billing"),
    ("Downgrade my plan", "I want to downgrade from the premium plan to the basic plan and get a prorated credit.", "Billing"),
    ("Missing payment confirmation", "I paid my invoice but never got a payment confirmation email. Can you confirm it went through?", "Billing"),
    ("Tax invoice needed", "Could you issue a tax invoice with our company VAT number for accounting purposes?", "Billing"),
    ("Cancel subscription", "Please cancel my subscription immediately and stop any future billing on my account.", "Billing"),
    ("Coupon code not applied", "I used a discount coupon at checkout but the full price was still charged. Please fix this.", "Billing"),
    ("Billing cycle change", "Can I switch my billing cycle from monthly to annual to save money?", "Billing"),

    # ---------------- TECHNICAL ----------------
    ("App keeps crashing", "The mobile app crashes every time I try to open the reports tab. This started after the latest update.", "Technical"),
    ("Cannot log in", "I keep getting an 'invalid credentials' error even though my password is correct. My account seems locked.", "Technical"),
    ("Website is down", "Your website has been down for the past hour and I can't access my dashboard at all.", "Technical"),
    ("Error 500 on checkout", "I get a server error 500 whenever I try to complete checkout. Please look into this bug.", "Technical"),
    ("Feature not working", "The export to CSV button does nothing when I click it. No file downloads and no error shows up.", "Technical"),
    ("Slow loading dashboard", "The dashboard takes over a minute to load every single time, it used to be instant.", "Technical"),
    ("API integration failing", "Our API calls to your endpoint are returning timeout errors since this morning.", "Technical"),
    ("Password reset not working", "I requested a password reset three times but never received the reset email.", "Technical"),
    ("Sync issue between devices", "My data isn't syncing between my phone app and desktop app anymore, they show different numbers.", "Technical"),
    ("Bug in search feature", "Searching for any keyword returns zero results even when matching items clearly exist.", "Technical"),
    ("Two factor authentication broken", "I'm not receiving the 2FA code by SMS so I can't log into my account at all.", "Technical"),
    ("Upload failing", "Every file I try to upload fails at 90 percent with a generic network error message.", "Technical"),

    # ---------------- HR ----------------
    ("Request for leave", "I would like to request two weeks of annual leave starting next month for a family trip.", "HR"),
    ("Payroll discrepancy", "My paycheck this month seems lower than usual and I'm not sure why. Can HR review my payslip?", "HR"),
    ("Benefits enrollment question", "When does open enrollment start for health insurance benefits this year?", "HR"),
    ("Onboarding paperwork", "I'm starting next Monday and haven't received my onboarding documents yet. Can you send them over?", "HR"),
    ("Sick leave policy", "What is the current company policy on paid sick leave and how many days am I entitled to?", "HR"),
    ("Request for employment letter", "I need an official employment verification letter for a visa application, can HR issue one?", "HR"),
    ("Complaint about coworker", "I would like to report a workplace conduct issue involving a colleague on my team confidentially.", "HR"),
    ("Update personal information", "I need to update my home address and emergency contact in the employee records system.", "HR"),
    ("Parental leave inquiry", "Could you explain the parental leave policy and how much notice I need to give before taking it?", "HR"),
    ("Performance review schedule", "When is my next performance review scheduled and who will be conducting it?", "HR"),
    ("Resignation notice", "I would like to formally submit my two weeks notice of resignation effective this Friday.", "HR"),
    ("Workplace accommodation request", "I need to request a reasonable workplace accommodation due to a medical condition.", "HR"),

    # ---------------- GENERAL ----------------
    ("Company office hours", "What are your customer support office hours and are you open on weekends?", "General"),
    ("General product question", "Does your product support integration with Google Calendar and Outlook?", "General"),
    ("Partnership inquiry", "We are interested in exploring a potential partnership with your company, who should we contact?", "General"),
    ("Feedback about service", "Just wanted to share some general feedback about my overall experience using your platform.", "General"),
    ("Press inquiry", "I'm a journalist writing an article about your company and would like to request an interview.", "General"),
    ("How to contact support", "What is the best way to reach your support team for urgent issues, phone or email?", "General"),
    ("Newsletter unsubscribe", "Please remove me from your marketing newsletter, I no longer wish to receive emails.", "General"),
    ("Company location question", "Where are your company headquarters located and do you have offices in Europe?", "General"),
    ("Career opportunities", "Are you currently hiring for remote software engineering roles? Where can I apply?", "General"),
    ("General thank you note", "I just wanted to say thank you, your team has been incredibly helpful this year.", "General"),
    ("Event invitation question", "Are you planning to attend any industry conferences this year that we could meet at?", "General"),
    ("Website feedback", "Your website navigation is a bit confusing, here is some general feedback on the layout.", "General"),
]
