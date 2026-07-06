class PublicServiceConnector:
    def __init__(self):
        print("🔌 Connecting to public services...")
    
    def get_train_status(self, train_number="12951"):
        return {
            'train': train_number,
            'status': '✅ Running on time',
            'current_station': 'New Delhi',
            'delay': '0 minutes',
            'message': f'🚂 Train {train_number} is on schedule'
        }
    
    def search_blood_bank(self, city="Mumbai"):
        return [
            {'name': '🩸 Red Cross Blood Bank', 'location': city, 'contact': '📞 1800-123-4567'},
            {'name': '🩸 Government Blood Bank', 'location': city, 'contact': '📞 1800-765-4321'},
            {'name': '🩸 Lions Club Blood Bank', 'location': city, 'contact': '📞 1800-987-6543'}
        ]
    
    def get_help(self):
        return {
            'helpline': '📞 Call 108 for emergency',
            'police': '📞 Call 100 for Police',
            'ambulance': '📞 Call 102 for Ambulance',
            'fire': '📞 Call 101 for Fire Department'
        }
    
    def search_hospital(self, city="Mumbai"):
        return {
            'hospitals': [
                {'name': '🏥 Apollo Hospital', 'location': city, 'contact': '📞 1800-111-222'},
                {'name': '🏥 Fortis Hospital', 'location': city, 'contact': '📞 1800-333-444'},
                {'name': '🏥 Government Hospital', 'location': city, 'contact': '📞 1800-555-666'}
            ],
            'message': f'🏥 Found hospitals near {city}'
        }
    
    def process_request(self, sign, query=""):
        if sign == 'train' or sign == 'status':
            return self.get_train_status(query or "12951")
        elif sign == 'blood':
            return self.search_blood_bank()
        elif sign == 'help':
            return self.get_help()
        elif sign == 'hospital':
            return self.search_hospital()
        elif sign == 'hello':
            return {'message': '👋 Hello! How can I help you today?'}
        elif sign == 'thankyou':
            return {'message': '🙏 You are welcome! Have a great day!'}
        else:
            return {
                'message': f'✋ You signed: {sign}',
                'suggestion': 'Try: train, status, blood, hospital, help, hello, thankyou'
            }