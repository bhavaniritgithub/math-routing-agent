class MockWebSearch:
    def __init__(self):
        # canned responses for demonstration
        self.canned = {
            'what is integral of sin(x)': {
                'answer': '2',
                'steps': ['Integral of sin(x) is -cos(x) + C (from 0 to pi gives 2)'],
                'source': 'mock:mathsite.org'
            },
            'pythagoras theorem proof': {
                'answer': 'a^2 + b^2 = c^2',
                'steps': ['...classic proof steps...'],
                'source': 'mock:euclid'
            }
        }

    def search_and_extract(self, query):
        q = query.lower().strip()
        for key in self.canned:
            if key in q:
                return {'answer': self.canned[key]['answer'], 'steps': self.canned[key]['steps'], 'source': self.canned[key]['source']}
        return None
