from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json

app = Flask(__name__)

# Sample hotel data
HOTEL_NAME = "Grand Horizon Hotel"
HOTEL_ADDRESS = "123 Beach Road, Paradise City"

# Room inventory
rooms = [
            {
                        "id": 1,
                                "type": "Standard Single",
                                        "price": 99,
                                                "available": True,
                                                        "capacity": 1,
                                                                "image": "ÌªèÔ∏è",
                                                                        "description": "Cozy room with city view"
                                                                            },
                {
                            "id": 2,
                                    "type": "Deluxe Double",
                                            "price": 199,
                                                    "available": True,
                                                            "capacity": 2,
                                                                    "image": "ÌªãÔ∏è",
                                                                            "description": "Spacious room with sea view"
                                                                                },
                    {
                                "id": 3,
                                        "type": "Family Suite",
                                                "price": 299,
                                                        "available": True,
                                                                "capacity": 4,
                                                                        "image": "Ìø†",
                                                                                "description": "Perfect for families with kids"
                                                                                    },
                        {
                                    "id": 4,
                                            "type": "Penthouse Suite",
                                                    "price": 499,
                                                            "available": False,
                                                                    "capacity": 6,
                                                                            "image": "Ìºä",
                                                                                    "description": "Luxury suite with private balcony"
                                                                                        },
                        ]

# Booking history (in-memory storage)
bookings = []

@app.route('/')
def index():
        """Render the main hotel booking page"""
            return render_template('index.html', 
                                                            hotel_name=HOTEL_NAME,
                                                            hotel_address=HOTEL_ADDRESS,
                                                            rooms=rooms)

            @app.route('/api/rooms')
            def get_rooms():
                    """Get all rooms with their availability"""
                        return jsonify({
                                    'success': True,
                                            'rooms': rooms,
                                                    'total_rooms': len(rooms),
                                                            'available_rooms': sum(1 for r in rooms if r['available'])
                                                                })

                        @app.route('/api/book', methods=['POST'])
                        def book_room():
                                """Book a room"""
                                    try:
                                                data = request.get_json()
                                                        room_id = data.get('room_id')
                                                                guest_name = data.get('guest_name', '').strip()
                                                                        check_in = data.get('check_in')
                                                                                check_out = data.get('check_out')
                                                                                        
                                                                                                # Validation
                                                                                                        if not room_id:
                                                                                                                        return jsonify({'success': False, 'message': 'Room ID is required'}), 400
                                                                                                                            
                                                                                                                            if not guest_name:
                                                                                                                                            return jsonify({'success': False, 'message': 'Guest name is required'}), 400
                                                                                                                                                
                                                                                                                                                # Find room
                                                                                                                                                        room = next((r for r in rooms if r['id'] == room_id), None)
                                                                                                                                                                if not room:
                                                                                                                                                                                return jsonify({'success': False, 'message': 'Room not found'}), 404
                                                                                                                                                                                    
                                                                                                                                                                                    # Check availability
                                                                                                                                                                                            if not room['available']:
                                                                                                                                                                                                            return jsonify({
                                                                                                                                                                                                                                'success': False, 
                                                                                                                                                                                                                                                'message': f"Room '{room['type']}' is already booked"
                                                                                                                                                                                                                                                            }), 400
                                                                                                                                                                                                                    
                                                                                                                                                                                                                    # Process booking
                                                                                                                                                                                                                            room['available'] = False
                                                                                                                                                                                                                                    booking = {
                                                                                                                                                                                                                                                        'booking_id': len(bookings) + 1,
                                                                                                                                                                                                                                                                    'room_id': room_id,
                                                                                                                                                                                                                                                                                'room_type': room['type'],
                                                                                                                                                                                                                                                                                            'guest_name': guest_name,
                                                                                                                                                                                                                                                                                                        'check_in': check_in,
                                                                                                                                                                                                                                                                                                                    'check_out': check_out,
                                                                                                                                                                                                                                                                                                                                'booking_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                                                                                                                                                                                                                                                                                                                                            'price': room['price']
                                                                                                                                                                                                                                                                                                                                                    }
                                                                                                                                                                                                                                            bookings.append(booking)
                                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                            return jsonify({
                                                                                                                                                                                                                                                                            'success': True,
                                                                                                                                                                                                                                                                                        'message': f"Booking confirmed for {guest_name}!",
                                                                                                                                                                                                                                                                                                    'booking': booking,
                                                                                                                                                                                                                                                                                                                'room': room
                                                                                                                                                                                                                                                                                                                        })
                                                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                                except Exception as e:
                                                                                                                                                                                                                                                                            return jsonify({'success': False, 'message': str(e)}), 500

                                                                                                                                                                                                                                                                        @app.route('/api/bookings')
                                                                                                                                                                                                                                                                        def get_bookings():
                                                                                                                                                                                                                                                                                """Get all bookings (for admin/debug purposes)"""
                                                                                                                                                                                                                                                                                    return jsonify({
                                                                                                                                                                                                                                                                                                'success': True,
                                                                                                                                                                                                                                                                                                        'bookings': bookings,
                                                                                                                                                                                                                                                                                                                'total_bookings': len(bookings)
                                                                                                                                                                                                                                                                                                                    })

                                                                                                                                                                                                                                                                                    @app.route('/api/cancel/<int:booking_id>', methods=['DELETE'])
                                                                                                                                                                                                                                                                                    def cancel_booking(booking_id):
                                                                                                                                                                                                                                                                                            """Cancel a booking and free up the room"""
                                                                                                                                                                                                                                                                                                booking = next((b for b in bookings if b['booking_id'] == booking_id), None)
                                                                                                                                                                                                                                                                                                    if not booking:
                                                                                                                                                                                                                                                                                                                return jsonify({'success': False, 'message': 'Booking not found'}), 404
                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                # Free the room
                                                                                                                                                                                                                                                                                                                    room = next((r for r in rooms if r['id'] == booking['room_id']), None)
                                                                                                                                                                                                                                                                                                                        if room:
                                                                                                                                                                                                                                                                                                                                    room['available'] = True
                                                                                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                                                                                            bookings.remove(booking)
                                                                                                                                                                                                                                                                                                                                                return jsonify({
                                                                                                                                                                                                                                                                                                                                                            'success': True,
                                                                                                                                                                                                                                                                                                                                                                    'message': f"Booking #{booking_id} cancelled successfully"
                                                                                                                                                                                                                                                                                                                                                                        })

                                                                                                                                                                                                                                                                                                                                                if __name__ == '__main__':
                                                                                                                                                                                                                                                                                                                                                        app.run(debug=True, host='0.0.0.0', port=5000)
