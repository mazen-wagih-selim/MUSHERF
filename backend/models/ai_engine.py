import math

class DecisionTreeRiskEngine:
    """
    A heuristic decision tree engine that evaluates academic risk
    based on expert rules before transitioning to a full ML model.
    """
    def __init__(self):
        # Base weights for general behavior
        self.absence_weight = 40.0
        self.late_weight = 10.0
        
        # Penalties for early warning signs
        self.consecutive_absence_penalty = 15.0  # Per consecutive absence > 1
        self.recent_absence_penalty = 10.0       # Penalty if absent in recent weeks
        
    def evaluate_risk(self, student_stats):
        """
        Evaluates risk score (0-100) based on multiple dimensions.
        """
        total = student_stats.get('total_sessions', 0)
        if total == 0:
            return 0.0, "لا توجد جلسات كافية للتقييم"
            
        absences = student_stats.get('absences', 0)
        lates = student_stats.get('lates', 0)
        max_streak = student_stats.get('max_streak', 0)
        recent_absences = student_stats.get('recent_absences', 0)
        
        absence_ratio = absences / total
        late_ratio = lates / total
        
        # 1. Base Score calculation
        base_risk = (absence_ratio * self.absence_weight) + (late_ratio * self.late_weight)
        
        # 2. Heuristic Penalties (The Decision Tree Rules)
        streak_penalty = max(0, max_streak - 1) * self.consecutive_absence_penalty
        recency_penalty = recent_absences * self.recent_absence_penalty
        
        # Total Risk
        total_risk = base_risk + streak_penalty + recency_penalty
        
        # Cap at 99% (100% means actual failure/deprivation)
        final_risk_pct = min(99.0, round(total_risk))
        
        # Determine logical reason
        reasons = []
        if max_streak >= 3:
            reasons.append(f"غياب متتالي خطير ({max_streak} أسابيع)")
        if absence_ratio >= 0.25:
            reasons.append("تجاوز الحد الأقصى لنسبة الغياب")
        if recent_absences > 0:
            reasons.append("غياب ملحوظ في الأسابيع الأخيرة")
            
        reason_msg = " و ".join(reasons) if reasons else "تراجع عام في الحضور"
        
        return final_risk_pct, reason_msg

class MetricsEvaluator:
    """
    Evaluates the performance of the AI Engine's predictions
    against actual end-of-semester outcomes (Ground Truth).
    """
    @staticmethod
    def calculate_metrics(predictions, ground_truths):
        """
        predictions: list of booleans (True if engine flagged as At Risk)
        ground_truths: list of booleans (True if student actually failed/deprived)
        """
        tp = sum(1 for p, t in zip(predictions, ground_truths) if p and t)
        fp = sum(1 for p, t in zip(predictions, ground_truths) if p and not t)
        fn = sum(1 for p, t in zip(predictions, ground_truths) if not p and t)
        tn = sum(1 for p, t in zip(predictions, ground_truths) if not p and not t)
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return {
            "precision": round(precision * 100, 2), # % of alerts that were actually real
            "recall": round(recall * 100, 2),       # % of failing students caught by the engine
            "f1_score": round(f1_score * 100, 2)    # Harmonic mean
        }

def generate_insights(students):
    engine = DecisionTreeRiskEngine()
    insights = []
    
    for s in students:
        # Avoid division by zero
        if s.get('total_sessions', 0) == 0:
            continue
            
        risk_pct, reason = engine.evaluate_risk(s)
        
        if risk_pct >= 85:
            insights.append({
                "student": s['name'],
                "risk": risk_pct,
                "level": "critical",
                "message": f"احتمالية حرمان خطيرة جداً ({risk_pct}%). السبب: {reason}. يُنصح بالتدخل الفوري."
            })
        elif risk_pct >= 60:
            insights.append({
                "student": s['name'],
                "risk": risk_pct,
                "level": "warning",
                "message": f"الطالب معرض للخطر ({risk_pct}%). السبب: {reason}."
            })
            
    # Sort insights by highest risk first
    insights.sort(key=lambda x: x['risk'], reverse=True)
    
    return insights
