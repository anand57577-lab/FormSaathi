import type { Language } from '../types'

const responses = [
  { keys: ['scholarship', 'student', 'college', 'engineering'], en: 'I can help with education support. The Post Matric Scholarship may be worth exploring. I can also help you prepare its document checklist.', te: 'విద్యా సహాయం కోసం నేను సహాయపడగలను. పోస్ట్ మెట్రిక్ స్కాలర్‌షిప్‌ను పరిశీలించండి. అవసరమైన పత్రాలను సిద్ధం చేయడంలో కూడా సహాయపడతాను.' },
  { keys: ['farmer', 'farm', 'agriculture', 'crop'], en: 'Let’s explore farmer support. PM-KISAN and Rythu Bima are useful demo starting points. We should verify your land and residence information.', te: 'రైతు సహాయ పథకాలను చూద్దాం. పీఎం-కిసాన్ మరియు రైతు బీమా మంచి ప్రారంభ ఎంపికలు. భూమి మరియు నివాస సమాచారాన్ని ధృవీకరించాలి.' },
  { keys: ['document', 'certificate', 'aadhaar'], en: 'Your checklist depends on the scheme. Common examples include identity, income, residence and bank records. Never share sensitive numbers in this demo.', te: 'పత్రాల జాబితా పథకాన్ని బట్టి మారుతుంది. గుర్తింపు, ఆదాయం, నివాసం మరియు బ్యాంకు పత్రాలు సాధారణ ఉదాహరణలు. ఈ డెమోలో సున్నితమైన సంఖ్యలను పంచుకోవద్దు.' },
  { keys: ['house', 'housing', 'home'], en: 'PMAY Urban may be relevant for housing support. Open its details to review the current demo requirements before using the official portal.', te: 'గృహ సహాయం కోసం PMAY అర్బన్ ఉపయోగకరంగా ఉండవచ్చు. అధికారిక పోర్టల్‌కు వెళ్లే ముందు డెమో అవసరాలను చూడండి.' },
  { keys: ['health', 'hospital', 'medical'], en: 'Ayushman Bharat PM-JAY may help eligible families with hospital care. I can guide you through a preparation check, but eligibility must be verified officially.', te: 'ఆయుష్మాన్ భారత్ PM-JAY అర్హులైన కుటుంబాలకు వైద్య సహాయం అందించవచ్చు. అర్హతను అధికారికంగా ధృవీకరించాలి.' },
]

export function getAssistantResponse(input: string, language: Language) {
  const value = input.toLowerCase()
  const match = responses.find((item) => item.keys.some((key) => value.includes(key)))
  if (match) return match[language]
  return language === 'te'
    ? 'మీ అవసరాన్ని అర్థం చేసుకుంటున్నాను. మీరు విద్య, వ్యవసాయం, ఆరోగ్యం, గృహం లేదా పత్రాల గురించి అడగవచ్చు.'
    : 'I’m here to help you prepare. Try asking about education, farming, health, housing, or the documents you may need.'
}
