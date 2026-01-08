import streamlit as st
import httpx
import json
import random
import re
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import time

class EnhancedGroqChatbot:
    """Enhanced Groq API-based chatbot with better error handling and styling"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.model = "llama-3.1-8b-instant"
        self.temperature = 0.7
        
    def test_api_connection(self) -> bool:
        """Test if API connection is working"""
        try:
            http_client = httpx.Client(trust_env=False, timeout=10.0)
            from groq import Groq
            client = Groq(api_key=self.api_key, http_client=http_client)
            
            # Simple test query
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": "Hello"}],
                model=self.model,
                temperature=0.1,
                stream=False,
                max_tokens=10
            )
            
            return bool(response.choices[0].message.content)
        except Exception as e:
            return False
        
    def get_response(self, user_query: str, system_prompt: str, analysis_context: str = None) -> str:
        """Get response from Groq API with enhanced error handling"""
        try:
            # Create HTTP client
            http_client = httpx.Client(trust_env=False, timeout=30.0)
            
            # Initialize Groq client
            from groq import Groq
            client = Groq(api_key=self.api_key, http_client=http_client)
            
            # Prepare messages
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": self._prepare_user_message(user_query, analysis_context)}
            ]
            
            # Get response
            response = client.chat.completions.create(
                messages=messages,
                model=self.model,
                temperature=self.temperature,
                stream=False,
                max_tokens=1000
            )
            
            # Check if response is empty
            if not response.choices[0].message.content:
                return "I apologize, but I received an empty response. Please try rephrasing your question or try again in a moment."
            
            return response.choices[0].message.content
            
        except Exception as e:
            return self._get_fallback_response(user_query, str(e))
    
    def _prepare_user_message(self, user_query: str, analysis_context: str = None) -> str:
        """Prepare user message with context"""
        if analysis_context:
            return f"Context: {analysis_context}\n\nQuestion: {user_query}"
        return user_query
    
    def _get_fallback_response(self, user_query: str, error: str) -> str:
        """Provide fallback response when API fails"""
        return f"""I apologize, but I'm experiencing technical difficulties connecting to my AI service. 
        
**Your Question:** {user_query}

**Error:** {error}

**What I can still help with:**
- Basic agricultural advice based on my knowledge base
- General farming recommendations
- Information about common agricultural practices

Please try rephrasing your question or contact support if the issue persists."""

class AdvancedFoundationalChatbot:
    """Advanced foundational chatbot without API dependencies"""
    
    def __init__(self):
        self.knowledge_base = self._build_comprehensive_knowledge_base()
        self.conversation_history = []
        self.user_profile = {}
        
    def _build_comprehensive_knowledge_base(self) -> Dict:
        """Build comprehensive knowledge base for Indian agriculture"""
        return {
            "crop_health": {
                "keywords": [
                    "crop health", "nutrient deficiency", "nitrogen", "potassium", "phosphorus", 
                    "chlorosis", "yellowing", "stunted growth", "leaf drop", "necrosis", 
                    "micronutrient", "iron", "zinc", "manganese", "copper", "boron", "molybdenum"
                ],
                "responses": [
                    "🌿 **Crop Health Analysis:** Yellowing leaves typically indicate nitrogen deficiency. Apply urea (46-0-0) at 50-100 kg/hectare. For potassium deficiency (brown leaf edges), use muriate of potash (0-0-60) at 40-60 kg/hectare.",
                    "🔬 **Nutrient Management:** Regular soil testing every 2-3 years is crucial. Most Indian soils are deficient in zinc and boron. Apply zinc sulfate (21% Zn) at 25 kg/hectare and borax at 10-15 kg/hectare.",
                    "🌱 **Organic Solutions:** Use farmyard manure (FYM) at 10-15 tonnes/hectare annually. Compost tea and vermicompost improve soil health and nutrient availability naturally."
                ],
                "detailed_info": {
                    "nitrogen_deficiency": "Yellowing starts from older leaves, stunted growth, reduced tillering in cereals",
                    "potassium_deficiency": "Brown scorching on leaf edges, weak stems, poor fruit quality",
                    "phosphorus_deficiency": "Purple/reddish leaves, delayed flowering, poor root development",
                    "iron_deficiency": "Yellow leaves with green veins (interveinal chlorosis), common in alkaline soils",
                    "zinc_deficiency": "Small leaves, short internodes, white spots on leaves"
                }
            },
            "pest_management": {
                "keywords": [
                    "pest", "insect", "aphid", "whitefly", "caterpillar", "borer", "mite", 
                    "thrips", "jassid", "mealybug", "scale", "control", "pesticide", "IPM",
                    "biological control", "natural enemies", "resistance"
                ],
                "responses": [
                    "🐛 **Integrated Pest Management (IPM):** Start with cultural practices (crop rotation, resistant varieties), then biological control (natural enemies), and finally chemical control if needed. This reduces pesticide resistance and environmental impact.",
                    "🌿 **Biological Control:** Encourage natural predators like ladybugs, lacewings, and parasitic wasps. Use Bacillus thuringiensis (Bt) for caterpillar control and neem-based products for sucking pests.",
                    "⚗️ **Chemical Control:** Use selective pesticides with proper timing. Apply early morning (6-8 AM) or evening (5-7 PM) for better efficacy. Rotate chemical groups to prevent resistance."
                ],
                "detailed_info": {
                    "aphids": "Sucking pests causing yellowing and stunting. Control with imidacloprid 0.3ml/liter or neem oil 2-3ml/liter",
                    "whiteflies": "Transmit viral diseases. Use yellow sticky traps and spray with acetamiprid 0.5g/liter",
                    "stem_borer": "Major pest of rice and maize. Use pheromone traps and spray with chlorantraniliprole 0.4ml/liter",
                    "bollworm": "Affects cotton and vegetables. Use Bt cotton varieties and spray with spinosad 0.5ml/liter"
                }
            },
            "weed_management": {
                "keywords": [
                    "weed", "herbicide", "weeding", "manual", "chemical", "mulching", 
                    "crop competition", "pre-emergence", "post-emergence", "resistance",
                    "broadleaf", "grassy", "sedges", "perennial"
                ],
                "responses": [
                    "🌱 **Weed Management Strategy:** Early intervention is key. Manual weeding is most effective for small farms, while herbicides work well for larger areas. Combine cultural, mechanical, and chemical methods.",
                    "🧪 **Herbicide Selection:** Pre-emergence herbicides (pendimethalin, atrazine) prevent weed germination. Post-emergence herbicides (glyphosate, 2,4-D) target growing weeds. Always follow label instructions.",
                    "🌾 **Cultural Control:** Crop rotation breaks weed cycles. Intercropping and mulching suppress weeds. Use competitive crop varieties and optimal plant density."
                ],
                "detailed_info": {
                    "pre_emergence": "Apply before crop and weed emergence. Pendimethalin 1-1.5 kg/hectare for rice and wheat",
                    "post_emergence": "Apply when weeds are actively growing. Glyphosate 1-2 kg/hectare for non-selective control",
                    "selective_herbicides": "2,4-D for broadleaf weeds in cereals, MCPA for grassy weeds in broadleaf crops"
                }
            },
            "irrigation": {
                "keywords": [
                    "irrigation", "watering", "drip", "sprinkler", "flood", "water stress", 
                    "drought", "moisture", "scheduling", "efficiency", "conservation"
                ],
                "responses": [
                    "💧 **Irrigation Efficiency:** Drip irrigation saves 30-50% water compared to flood irrigation. It's ideal for vegetables, fruits, and cash crops. Maintain soil moisture at 60-80% of field capacity.",
                    "⏰ **Irrigation Scheduling:** Water based on crop growth stage. Critical periods are flowering and fruit development. Use tensiometers or soil moisture sensors for accurate timing.",
                    "🌡️ **Water Stress Management:** Symptoms include wilting, leaf curling, and reduced growth. Check soil moisture 2-3 inches deep. Avoid overwatering to prevent root diseases."
                ],
                "detailed_info": {
                    "drip_irrigation": "Saves water, reduces weeds, improves yield. Cost: ₹50,000-80,000/hectare",
                    "sprinkler_irrigation": "Good for cereals and vegetables. Uniform water distribution, reduces labor",
                    "flood_irrigation": "Traditional method for rice. High water use but simple to implement"
                }
            },
            "soil_management": {
                "keywords": [
                    "soil", "fertility", "organic matter", "compost", "manure", "pH", 
                    "drainage", "tilth", "structure", "microbes", "earthworms"
                ],
                "responses": [
                    "🌍 **Soil Health:** Healthy soil contains 3-5% organic matter. Add compost or farmyard manure regularly to improve soil structure, fertility, and water retention.",
                    "📊 **Soil Testing:** Test soil every 2-3 years for pH, nutrients, and organic matter. Most crops prefer pH 6.0-7.0. Use lime to raise pH or sulfur to lower it.",
                    "🪱 **Biological Activity:** Encourage earthworms and beneficial microbes by avoiding excessive tillage and using organic amendments. This improves soil structure naturally."
                ],
                "detailed_info": {
                    "soil_ph": "Rice: 5.5-6.5, Wheat: 6.0-7.0, Cotton: 6.0-8.0, Vegetables: 6.0-7.0",
                    "organic_matter": "Target 3-5% in topsoil. Add 10-15 tonnes FYM/hectare annually",
                    "drainage": "Good drainage prevents waterlogging and root diseases. Add organic matter to improve structure"
                }
            },
            "crop_selection": {
                "keywords": [
                    "crop selection", "variety", "season", "climate", "soil type", 
                    "market demand", "profitability", "rotation", "intercropping"
                ],
                "responses": [
                    "🌾 **Crop Selection Criteria:** Choose crops based on soil type, climate, water availability, market demand, and your experience. Rice grows well in clay soils, pulses prefer well-drained soils.",
                    "🔄 **Crop Rotation:** Rotate crops to break pest cycles and improve soil fertility. Good rotations: rice-wheat-pulses, maize-soybean-wheat, cotton-groundnut.",
                    "💰 **Profitability:** High-value crops like vegetables and spices can be profitable but require more management. Start with crops you're familiar with and gradually diversify."
                ],
                "detailed_info": {
                    "kharif_crops": "Rice, maize, cotton, sugarcane, groundnut, soybean (June-October)",
                    "rabi_crops": "Wheat, barley, mustard, chickpea, potato (October-March)",
                    "zaid_crops": "Vegetables, watermelon, cucumber (March-June)"
                }
            },
            "weather_climate": {
                "keywords": [
                    "weather", "climate", "rainfall", "temperature", "monsoon", 
                    "drought", "flood", "season", "climate change", "adaptation"
                ],
                "responses": [
                    "🌧️ **Monsoon Management:** Indian agriculture depends heavily on monsoon rains. Plan cropping calendar around monsoon patterns. Early monsoon crops: rice, maize. Late monsoon crops: wheat, mustard.",
                    "🌡️ **Climate Adaptation:** Climate change affects rainfall patterns. Use drought-resistant varieties, water conservation techniques, and adjust planting dates based on weather forecasts.",
                    "📊 **Weather Monitoring:** Track temperature, rainfall, and humidity. Sudden changes can stress crops, especially during flowering and fruiting stages."
                ],
                "detailed_info": {
                    "monsoon_onset": "Normal onset: June 1st, Early: May 15-31, Late: June 15-30",
                    "drought_tolerance": "Pearl millet, sorghum, chickpea are drought-tolerant crops",
                    "flood_tolerance": "Rice varieties like Swarna Sub-1 are flood-tolerant"
                }
            },
            "government_schemes": {
                "keywords": [
                    "government", "scheme", "subsidy", "loan", "insurance", "PM Kisan", 
                    "soil health card", "fertilizer", "PMFBY", "KUSUM"
                ],
                "responses": [
                    "🏛️ **PM Kisan Scheme:** Provides ₹6,000 per year to small and marginal farmers in three installments. Direct benefit transfer to bank accounts.",
                    "📋 **Soil Health Card:** Free soil testing every 3 years. Provides recommendations for fertilizers and soil amendments. Available at Krishi Vigyan Kendras (KVKs).",
                    "🛡️ **Crop Insurance (PMFBY):** Protects against weather-related losses. Premium subsidized by government. Covers yield loss due to drought, flood, pests, diseases."
                ],
                "detailed_info": {
                    "pm_kisan": "₹6,000/year in 3 installments. Eligibility: Landholding up to 2 hectares",
                    "soil_health_card": "Free every 3 years. Tests pH, NPK, micronutrients, organic matter",
                    "crop_insurance": "Premium: 1.5-2% of sum insured. Covers yield loss and prevented sowing"
                }
            },
            "general_farming": {
                "keywords": [
                    "farming", "agriculture", "farmer", "crop", "yield", "profit", 
                    "income", "sustainability", "organic", "precision", "technology"
                ],
                "responses": [
                    "🌱 **Sustainable Farming:** Use crop rotation, organic fertilizers, and integrated pest management. These practices improve long-term profitability and environmental health.",
                    "📊 **Record Keeping:** Track inputs, yields, and costs to identify profitable practices. Use farm management apps or simple spreadsheets for better decision-making.",
                    "🤝 **Farmer Networks:** Join farmer groups or cooperatives to share knowledge, access better prices, and reduce input costs through bulk purchasing."
                ],
                "detailed_info": {
                    "sustainable_practices": "Crop rotation, organic farming, water conservation, biodiversity",
                    "record_keeping": "Track inputs, outputs, weather, pest incidence, yields",
                    "farmer_cooperatives": "Better prices, bulk purchasing, knowledge sharing, access to credit"
                }
            }
        }
    
    def find_best_category(self, user_input: str) -> Tuple[str, float]:
        """Find the best matching category with confidence score"""
        user_input_lower = user_input.lower()
        best_category = "general_farming"
        best_score = 0
        
        for category, data in self.knowledge_base.items():
            score = sum(1 for keyword in data["keywords"] if keyword in user_input_lower)
            if score > best_score:
                best_score = score
                best_category = category
        
        confidence = min(best_score / len(self.knowledge_base[best_category]["keywords"]), 1.0)
        return best_category, confidence
    
    def generate_response(self, user_input: str) -> str:
        """Generate comprehensive response based on user input"""
        category, confidence = self.find_best_category(user_input)
        
        # Get base response
        responses = self.knowledge_base[category]["responses"]
        base_response = random.choice(responses)
        
        # Add specific information
        specific_info = self._get_specific_information(user_input, category)
        
        # Add contextual advice
        contextual_advice = self._get_contextual_advice(user_input, category)
        
        # Add helpful tips
        tips = self._get_helpful_tips(category)
        
        # Combine all parts
        response_parts = [base_response]
        
        if specific_info:
            response_parts.append(f"\n📋 **Specific Information:**\n{specific_info}")
        
        if contextual_advice:
            response_parts.append(f"\n💡 **Additional Advice:**\n{contextual_advice}")
        
        if tips:
            response_parts.append(f"\n🌟 **Pro Tip:** {tips}")
        
        # Add confidence indicator
        if confidence > 0.7:
            response_parts.append(f"\n✅ **Confidence Level:** High ({confidence:.0%})")
        elif confidence > 0.4:
            response_parts.append(f"\n⚠️ **Confidence Level:** Medium ({confidence:.0%})")
        else:
            response_parts.append(f"\n❓ **Confidence Level:** Low ({confidence:.0%}) - Please provide more specific details")
        
        return "\n".join(response_parts)
    
    def _get_specific_information(self, user_input: str, category: str) -> str:
        """Get specific information based on user input"""
        user_input_lower = user_input.lower()
        detailed_info = self.knowledge_base[category].get("detailed_info", {})
        
        # Check for specific crop mentions
        crops = ["rice", "wheat", "maize", "cotton", "sugarcane", "vegetable", "tomato", "potato", "onion"]
        mentioned_crops = [crop for crop in crops if crop in user_input_lower]
        
        if mentioned_crops:
            crop_info = {
                "rice": "Requires 2-3 inches standing water, transplanting at 25-30 days, harvest at 30-35% moisture",
                "wheat": "Sow in October-November, requires 4-5 irrigations, harvest when grain moisture is 20-25%",
                "maize": "Plant spacing 60x25 cm, requires 6-8 irrigations, harvest when husk turns brown",
                "cotton": "Plant in April-May, requires 8-10 irrigations, harvest when bolls open 60-70%",
                "sugarcane": "Plant in February-March, requires heavy irrigation, harvest after 12-18 months",
                "vegetable": "Requires frequent irrigation, regular harvesting, use drip irrigation for efficiency"
            }
            return crop_info.get(mentioned_crops[0], "")
        
        # Check for specific issues
        issues = ["nitrogen", "potassium", "phosphorus", "iron", "zinc", "aphid", "whitefly", "borer"]
        mentioned_issues = [issue for issue in issues if issue in user_input_lower]
        
        if mentioned_issues and mentioned_issues[0] in detailed_info:
            return detailed_info[mentioned_issues[0]]
        
        return ""
    
    def _get_contextual_advice(self, user_input: str, category: str) -> str:
        """Get contextual advice based on user input"""
        user_input_lower = user_input.lower()
        
        if "cost" in user_input_lower or "price" in user_input_lower or "expensive" in user_input_lower:
            cost_advice = {
                "crop_health": "Soil testing costs ₹500-1000 per sample but saves ₹5000-10000 in fertilizer costs",
                "pest_management": "IPM reduces pesticide costs by 30-50% while maintaining effective control",
                "weed_management": "Manual weeding costs ₹2000-3000/hectare, herbicides cost ₹1000-2000/hectare",
                "irrigation": "Drip irrigation costs ₹50,000-80,000/hectare but saves 30-50% water and increases yield by 20-30%"
            }
            return cost_advice.get(category, "Consider cost-benefit analysis for all agricultural inputs")
        
        if "organic" in user_input_lower or "natural" in user_input_lower:
            organic_advice = {
                "crop_health": "Use organic fertilizers like compost, vermicompost, and biofertilizers for sustainable soil health",
                "pest_management": "Neem oil, garlic extract, and biological control agents are effective organic pest control methods",
                "weed_management": "Mulching, crop rotation, and manual weeding are effective organic weed control methods",
                "irrigation": "Organic mulching helps conserve soil moisture and reduces irrigation requirements"
            }
            return organic_advice.get(category, "Organic farming practices improve long-term sustainability and soil health")
        
        return ""
    
    def _get_helpful_tips(self, category: str) -> str:
        """Get helpful tips for specific categories"""
        tips = {
            "crop_health": "Take photos of affected plants and soil for better diagnosis. Regular field visits help detect problems early.",
            "pest_management": "Encourage natural predators by avoiding broad-spectrum pesticides. Use pheromone traps for monitoring.",
            "weed_management": "Weed when soil is moist - it's easier to pull and reduces soil disturbance. Use proper herbicide timing.",
            "irrigation": "Use a simple tensiometer or soil moisture probe to monitor soil moisture levels accurately.",
            "soil_management": "Test soil every 2-3 years to track changes in fertility and pH. Keep soil test reports for comparison.",
            "crop_selection": "Visit local markets to understand demand and pricing before choosing crops. Consider your soil and water resources.",
            "weather_climate": "Keep a weather diary to track patterns and plan farming activities. Use weather apps for forecasts.",
            "government_schemes": "Visit your local Krishi Vigyan Kendra (KVK) for the latest information on government schemes and subsidies.",
            "general_farming": "Network with other farmers in your area to share knowledge and experiences. Join farmer groups or cooperatives."
        }
        
        return tips.get(category, "Keep learning and adapting your farming practices based on local conditions and experiences.")

def create_chat_interface(sector_name: str, analysis_context: str = None, use_api: bool = True, unique_key: str = None):
    """Create enhanced chat interface for both API and non-API chatbots"""
    
    # Initialize session state
    chat_key = f"chat_history_{sector_name}"
    if chat_key not in st.session_state:
        st.session_state[chat_key] = []
    
    # Initialize message processing flag
    process_key = f"process_message_{unique_key or sector_name}"
    if process_key not in st.session_state:
        st.session_state[process_key] = False
    
    # Initialize pending message
    pending_key = f"pending_message_{unique_key or sector_name}"
    if pending_key not in st.session_state:
        st.session_state[pending_key] = ""
    
    # Chatbot initialization
    if use_api:
        from config import GROQ_API_KEY
        chatbot = EnhancedGroqChatbot(GROQ_API_KEY)
        
        # Test API connection
        if not chatbot.test_api_connection():
            st.error("⚠️ API connection test failed. Switching to foundational mode.")
            use_api = False
            if f"foundational_chatbot_{sector_name}" not in st.session_state:
                st.session_state[f"foundational_chatbot_{sector_name}"] = AdvancedFoundationalChatbot()
            chatbot = st.session_state[f"foundational_chatbot_{sector_name}"]
            chatbot_type = "Foundational AI (API Failed)"
            chatbot_icon = "🧠"
        else:
            chatbot_type = "API-Powered"
            chatbot_icon = "🤖"
    else:
        if f"foundational_chatbot_{sector_name}" not in st.session_state:
            st.session_state[f"foundational_chatbot_{sector_name}"] = AdvancedFoundationalChatbot()
        chatbot = st.session_state[f"foundational_chatbot_{sector_name}"]
        chatbot_type = "Foundational AI"
        chatbot_icon = "🧠"
    
    # Chat interface styling
    status_color = "#2E8B57" if "API-Powered" in chatbot_type else "#FFA500" if "API Failed" in chatbot_type else "#6C757D"
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); 
                padding: 1.5rem; border-radius: 15px; margin: 1rem 0; 
                border: 2px solid {status_color}; box-shadow: 0 8px 25px rgba(0,0,0,0.1);">
        <h3 style="color: {status_color}; margin-bottom: 1rem; text-align: center;">
            {chatbot_icon} Krishi Sahayak {chatbot_type} Assistant
        </h3>
        <p style="text-align: center; color: #666; margin-bottom: 1rem;">
            Specialized in {sector_name.replace('_', ' ').title()} - Ask me anything!
        </p>
        <p style="text-align: center; color: {status_color}; font-size: 0.9rem; margin: 0;">
            Status: {'🟢 Connected' if 'API-Powered' in chatbot_type else '🟡 Fallback Mode' if 'API Failed' in chatbot_type else '🔵 Foundational Mode'} | Messages: {len(st.session_state[chat_key])}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display chat history
    chat_container = st.container()
    with chat_container:
        if len(st.session_state[chat_key]) == 0:
            st.info("💬 No messages yet. Type a message below to get started!")
        else:
            for i, message in enumerate(st.session_state[chat_key]):
                if message['role'] == 'user':
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%); 
                                padding: 1rem; border-radius: 15px; margin: 0.5rem 0; 
                                border-left: 4px solid #2196f3; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                        <strong style="color: #0d47a1;">👤 You:</strong><br>
                        <span style="color: #2d2d2d;">{message['content']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #f0fff0 0%, #c8e6c9 100%); 
                                padding: 1rem; border-radius: 15px; margin: 0.5rem 0; 
                                border-left: 4px solid #4caf50; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                        <strong style="color: #1b5e20;">{chatbot_icon} Krishi Sahayak:</strong><br>
                        <div style="color: #2d2d2d; line-height: 1.6;">{message['content']}</div>
                    </div>
                    """, unsafe_allow_html=True)
    
    # Simple text input without form to prevent redirection issues
    user_input = st.text_input(
        f"Ask about {sector_name.replace('_', ' ').title()}...", 
        placeholder="Type your question here and press Enter...",
        key=f"text_input_{unique_key or sector_name}"
    )
    
    # Process message when there's new input
    if user_input and user_input != st.session_state.get(f"last_input_{unique_key or sector_name}", ""):
        # Store the current input
        st.session_state[f"last_input_{unique_key or sector_name}"] = user_input
        
        # Add user message
        st.session_state[chat_key].append({
            'role': 'user',
            'content': user_input,
            'timestamp': datetime.now()
        })
        
        # Generate response
        with st.spinner(f"{chatbot_icon} Thinking..."):
            try:
                if use_api:
                    from config import CHATBOT_PROMPTS
                    system_prompt = CHATBOT_PROMPTS.get(sector_name, "You are a helpful agricultural assistant.")
                    response = chatbot.get_response(user_input, system_prompt, analysis_context)
                    
                    # If API response is empty or error-like, fallback to foundational
                    if not response or "apologize" in response.lower() or "error" in response.lower():
                        if f"foundational_chatbot_{sector_name}" not in st.session_state:
                            st.session_state[f"foundational_chatbot_{sector_name}"] = AdvancedFoundationalChatbot()
                        foundational_chatbot = st.session_state[f"foundational_chatbot_{sector_name}"]
                        response = foundational_chatbot.generate_response(user_input)
                else:
                    response = chatbot.generate_response(user_input)
                
                # Check if response is empty or None
                if not response or response.strip() == "":
                    response = f"I apologize, but I couldn't generate a proper response to your question: '{user_input}'. Please try rephrasing your question or ask something else about {sector_name.replace('_', ' ').title()}."
                
            except Exception as e:
                response = f"I apologize, but I encountered an error while processing your question: '{user_input}'. Error: {str(e)}. Please try again or contact support if the issue persists."
        
        # Add bot response
        st.session_state[chat_key].append({
            'role': 'assistant',
            'content': response,
            'timestamp': datetime.now()
        })
        
        # Show success message
        st.success("✅ Response generated! Check the chat above.")
        
        # Force a rerun only to update the display
        st.rerun()
    
    # Control buttons - no forms to prevent redirection
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True, key=f"clear_chat_{unique_key or sector_name}"):
            st.session_state[chat_key] = []
            st.success("✅ Chat cleared!")
    
    with col2:
        if st.button("📋 Export Chat", use_container_width=True, key=f"export_chat_{unique_key or sector_name}"):
            chat_export = {
                "sector": sector_name,
                "chatbot_type": chatbot_type,
                "timestamp": datetime.now().isoformat(),
                "messages": st.session_state[chat_key]
            }
            st.download_button(
                label="📄 Download Chat",
                data=json.dumps(chat_export, indent=2, default=str),
                file_name=f"chat_export_{sector_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                key=f"download_chat_{unique_key or sector_name}"
            )
    
    with col3:
        if st.button("🔄 Switch Mode", use_container_width=True, key=f"switch_mode_{unique_key or sector_name}"):
            st.session_state[f"use_api_{sector_name}"] = not st.session_state.get(f"use_api_{sector_name}", True)
            st.success("✅ Mode switched!")
    
    # Quick action buttons
    st.markdown("### 🚀 Quick Actions")
    
    quick_actions = {
        "crop_health": [
            "How to diagnose nutrient deficiency?",
            "What are the symptoms of nitrogen deficiency?",
            "How to improve soil health?"
        ],
        "pest_detection": [
            "How to control aphids naturally?",
            "What is Integrated Pest Management?",
            "How to identify pest damage?"
        ],
        "weed_detection": [
            "When to apply herbicides?",
            "How to control weeds organically?",
            "What is the best weed management strategy?"
        ],
        "irrigation_management": [
            "How to schedule irrigation?",
            "What is drip irrigation?",
            "How to conserve water in farming?"
        ]
    }
    
    if sector_name in quick_actions:
        cols = st.columns(len(quick_actions[sector_name]))
        for i, action in enumerate(quick_actions[sector_name]):
            with cols[i]:
                if st.button(action, use_container_width=True, key=f"quick_{i}_{unique_key or sector_name}"):
                    st.session_state[chat_key].append({
                        'role': 'user',
                        'content': action,
                        'timestamp': datetime.now()
                    })
                    
                    with st.spinner(f"{chatbot_icon} Thinking..."):
                        try:
                            if use_api:
                                from config import CHATBOT_PROMPTS
                                system_prompt = CHATBOT_PROMPTS.get(sector_name, "You are a helpful agricultural assistant.")
                                response = chatbot.get_response(action, system_prompt, analysis_context)
                            else:
                                response = chatbot.generate_response(action)
                            
                            # Check if response is empty or None
                            if not response or response.strip() == "":
                                response = f"I apologize, but I couldn't generate a proper response to: '{action}'. Please try asking a different question."
                            
                        except Exception as e:
                            response = f"I encountered an error while processing: '{action}'. Error: {str(e)}. Please try again."
                    
                    st.session_state[chat_key].append({
                        'role': 'assistant',
                        'content': response,
                        'timestamp': datetime.now()
                    })
                    st.success("✅ Response generated! Check the chat above.")
