from django import template
register = template.Library()
TRANSLATIONS = {
'bn': {
'Home':'হোম','About Us':'আমাদের সম্পর্কে','Kali Mandir':'কালী মন্দির','Durga Pujo':'দুর্গাপূজা','Donate':'দান','Contact Us':'যোগাযোগ','Language':'ভাষা',
'Discover BCS':'BCS সম্পর্কে জানুন','Explore Durga Pujo':'দুর্গাপূজা দেখুন','Upcoming Events':'আসন্ন অনুষ্ঠান','Festival & Events':'উৎসব ও অনুষ্ঠান','Posts, News & Festival Events':'পোস্ট, খবর ও উৎসবের অনুষ্ঠান','Today\'s Panchang':'আজকের পঞ্জিকা','View event list':'অনুষ্ঠানের তালিকা দেখুন',
'Latest from BCS':'BCS-এর সাম্প্রতিক খবর','Read story →':'গল্প পড়ুন →','Learn More':'আরও জানুন','Read more':'আরও পড়ুন','Download PDF':'PDF ডাউনলোড করুন',
'Be part of the BCS family.':'BCS পরিবারের অংশ হোন।','About BCS':'BCS সম্পর্কে','Kali Mandir':'কালী মন্দির','Support BCS':'BCS-কে সহায়তা করুন',
'Our Purpose':'আমাদের উদ্দেশ্য','Culture in everyday life':'দৈনন্দিন জীবনে সংস্কৃতি','A community with roots':'শিকড়-সংযুক্ত একটি সম্প্রদায়','Daily rituals':'দৈনিক আচার','Faith & community':'ভক্তি ও সম্প্রদায়',
'Every contribution matters':'প্রতিটি অনুদান গুরুত্বপূর্ণ','Donation details':'অনুদানের তথ্য','Connect with the Bengalee Cultural Society':'বেঙ্গলি কালচারাল সোসাইটির সঙ্গে যোগাযোগ করুন',
'Name':'নাম','Mobile':'মোবাইল','Email':'ইমেল','Message':'বার্তা','Send message':'বার্তা পাঠান','69 Years of Sharodiya Celebrations':'৬৯ বছরের শারদীয় উদযাপন',
'69th Sri Sri Durga Puja 2026':'৬৯তম শ্রী শ্রী দুর্গাপূজা ২০২৬','Durga Pujo Itinerary':'দুর্গাপূজার অনুষ্ঠানসূচি','Important Information':'গুরুত্বপূর্ণ তথ্য',
'Programme & Download':'অনুষ্ঠানসূচি ও ডাউনলোড','Today\'s Vrat':'আজকের ব্রত','Shubh Muhurat':'শুভ মুহূর্ত','Open-source Panchang':'ওপেন-সোর্স পঞ্জিকা','View the detailed Panchang':'বিস্তারিত পঞ্জিকা দেখুন',
'English':'ইংরেজি','Hindi':'হিন্দি','Bengali':'বাংলা',
},
'hi': {
'Home':'होम','About Us':'हमारे बारे में','Kali Mandir':'काली मंदिर','Durga Pujo':'दुर्गा पूजा','Donate':'दान करें','Contact Us':'संपर्क करें','Language':'भाषा',
'Discover BCS':'BCS के बारे में','Explore Durga Pujo':'दुर्गा पूजा देखें','Upcoming Events':'आगामी कार्यक्रम','Festival & Events':'उत्सव एवं कार्यक्रम','Posts, News & Festival Events':'पोस्ट, समाचार एवं उत्सव कार्यक्रम','Today\'s Panchang':'आज का पंचांग','View event list':'कार्यक्रम सूची देखें',
'Latest from BCS':'BCS से नवीनतम','Read story →':'पूरी खबर पढ़ें →','Learn More':'और जानें','Read more':'और पढ़ें','Download PDF':'PDF डाउनलोड करें',
'Be part of the BCS family.':'BCS परिवार का हिस्सा बनें।','About BCS':'BCS के बारे में','Support BCS':'BCS का समर्थन करें',
'Our Purpose':'हमारा उद्देश्य','Culture in everyday life':'दैनिक जीवन में संस्कृति','A community with roots':'जड़ों से जुड़ा समुदाय','Daily rituals':'दैनिक पूजा-अनुष्ठान','Faith & community':'आस्था और समुदाय',
'Every contribution matters':'हर योगदान महत्वपूर्ण है','Donation details':'दान विवरण','Connect with the Bengalee Cultural Society':'बेंगली कल्चरल सोसाइटी से संपर्क करें',
'Name':'नाम','Mobile':'मोबाइल','Email':'ईमेल','Message':'संदेश','Send message':'संदेश भेजें','69 Years of Sharodiya Celebrations':'शारदीय उत्सव के 69 वर्ष',
'69th Sri Sri Durga Puja 2026':'69वीं श्री श्री दुर्गा पूजा 2026','Durga Pujo Itinerary':'दुर्गा पूजा कार्यक्रम','Important Information':'महत्वपूर्ण जानकारी',
'Programme & Download':'कार्यक्रम और डाउनलोड','Today\'s Vrat':'आज का व्रत','Shubh Muhurat':'शुभ मुहूर्त','Open-source Panchang':'ओपन-सोर्स पंचांग','View the detailed Panchang':'विस्तृत पंचांग देखें',
'English':'अंग्रेज़ी','Hindi':'हिन्दी','Bengali':'बंगाली',
}}
@register.filter
def tr(value, lang='en'):
    return TRANSLATIONS.get(lang, {}).get(str(value), value)
