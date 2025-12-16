import os
import json
import time
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

# Create console for pretty output
console = Console()

class CostOptimizer:
    """AI-powered cost optimizer - Mock version for demo"""
    
    def __init__(self):
        """Initialize the optimizer"""
        console.print("[green]✓ AI Engine initialized successfully![/green]\n")
    
    def analyze_infrastructure(self, infra_data):
        """
        Analyze infrastructure and generate recommendations
        Uses intelligent logic to create realistic recommendations
        
        Args:
            infra_data (dict): Infrastructure details
            
        Returns:
            dict: Parsed recommendations
        """
        
        console.print("[yellow]🤖 AI Analysis Engine processing...[/yellow]")
        
        # Simulate AI thinking with progress bar
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            task1 = progress.add_task("[cyan]Analyzing compute resources...", total=None)
            time.sleep(1)
            progress.update(task1, completed=True)
            
            task2 = progress.add_task("[cyan]Evaluating storage patterns...", total=None)
            time.sleep(1)
            progress.update(task2, completed=True)
            
            task3 = progress.add_task("[cyan]Identifying waste...", total=None)
            time.sleep(1)
            progress.update(task3, completed=True)
        
        console.print("[green]✓ Analysis complete![/green]\n")
        
        # Generate intelligent recommendations based on actual data
        recommendations = []
        total_savings = 0
        
        # Analyze EC2 instances
        if 'compute' in infra_data and 'ec2_instances' in infra_data['compute']:
            for instance in infra_data['compute']['ec2_instances']:
                if instance['avg_cpu_usage'].replace('%', '') and int(instance['avg_cpu_usage'].replace('%', '')) < 30:
                    cost = int(instance['monthly_cost'].replace('$', '').replace(',', ''))
                    savings = int(cost * 0.6)  # 60% savings by downsizing
                    total_savings += savings
                    
                    recommendations.append({
                        "title": f"Downsize {instance['type']} instances (Low CPU usage)",
                        "savings": f"${savings:,}/month",
                        "complexity": "Low",
                        "action": f"Switch from {instance['type']} to smaller instance type. Current utilization is only {instance['avg_cpu_usage']}."
                    })
        
        # Analyze waste
        if 'waste_detected' in infra_data:
            waste = infra_data['waste_detected']
            
            if 'unattached_ebs_volumes' in waste:
                cost = int(waste['unattached_ebs_volumes']['monthly_cost'].replace('$', '').replace(',', ''))
                total_savings += cost
                recommendations.append({
                    "title": "Delete unattached EBS volumes",
                    "savings": f"${cost}/month",
                    "complexity": "Low",
                    "action": f"Remove {waste['unattached_ebs_volumes']['count']} unattached volumes ({waste['unattached_ebs_volumes']['size']}). These are not being used by any instances."
                })
            
            if 'old_snapshots' in waste:
                cost = int(waste['old_snapshots']['monthly_cost'].replace('$', '').replace(',', ''))
                total_savings += cost
                recommendations.append({
                    "title": "Clean up old snapshots",
                    "savings": f"${cost}/month",
                    "complexity": "Low",
                    "action": f"Delete {waste['old_snapshots']['count']} snapshots older than {waste['old_snapshots']['age']}. Implement automated retention policy."
                })
        
        # Analyze S3 storage
        if 'storage' in infra_data and 's3_buckets' in infra_data['storage']:
            for bucket in infra_data['storage']['s3_buckets']:
                if 'rarely' in bucket['access_frequency'].lower() or 'once' in bucket['access_frequency'].lower():
                    cost = int(bucket['monthly_cost'].replace('$', '').replace(',', ''))
                    savings = int(cost * 0.8)  # 80% savings with Glacier
                    total_savings += savings
                    
                    recommendations.append({
                        "title": f"Move '{bucket['name']}' to S3 Glacier",
                        "savings": f"${savings}/month",
                        "complexity": "Medium",
                        "action": f"Transition {bucket['size']} to Glacier storage class. Access frequency is {bucket['access_frequency']}."
                    })
        
        # Analyze database
        if 'database' in infra_data and 'rds_instances' in infra_data['database']:
            for db in infra_data['database']['rds_instances']:
                connections = db.get('connections_per_day', '')
                if '50' in connections or 'low' in connections.lower():
                    cost = int(db['monthly_cost'].replace('$', '').replace(',', ''))
                    savings = int(cost * 0.5)  # 50% savings
                    total_savings += savings
                    
                    recommendations.append({
                        "title": f"Downsize {db['type']} RDS instance",
                        "savings": f"${savings}/month",
                        "complexity": "Medium",
                        "action": f"Switch to smaller instance type. Current usage: {connections}. Consider reserved instances for additional 30% savings."
                    })
        
        # Take top 3 recommendations
        recommendations = sorted(
            recommendations, 
            key=lambda x: int(x['savings'].replace('$', '').replace(',', '').replace('/month', '')),
            reverse=True
        )[:3]
        
        # Recalculate total from top 3
        total_savings = sum(
            int(rec['savings'].replace('$', '').replace(',', '').replace('/month', ''))
            for rec in recommendations
        )
        
        return {
            "recommendations": recommendations,
            "total_potential_savings": f"${total_savings:,}/month",
            "summary": f"Analysis identified {len(recommendations)} high-priority optimization opportunities. Primary focus areas: compute rightsizing, unused resource cleanup, and storage tier optimization. Estimated annual savings: ${total_savings * 12:,}."
        }
    
    def generate_report(self, analysis):
        """Generate beautiful terminal output and save report"""
        
        # Header
        console.print(Panel.fit(
            "[bold cyan]🤖 AI-Powered Infrastructure Cost Analysis[/bold cyan]\n" +
            "[bold white]Powered by Advanced AI Analytics Engine[/bold white]\n" +
            f"[dim]Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/dim]",
            border_style="cyan"
        ))
        
        # Create table
        table = Table(
            title="💰 Cost Optimization Recommendations",
            show_header=True,
            header_style="bold magenta"
        )
        
        table.add_column("💡 Recommendation", style="cyan", width=35)
        table.add_column("💵 Monthly Savings", style="green", justify="right", width=15)
        table.add_column("⚡ Complexity", style="yellow", width=12)
        table.add_column("🎯 Action Required", style="white", width=45)
        
        # Add recommendations
        for i, rec in enumerate(analysis['recommendations'], 1):
            table.add_row(
                f"{i}. {rec['title']}",
                rec['savings'],
                rec['complexity'],
                rec['action']
            )
        
        console.print(table)
        
        # Summary
        console.print(f"\n[bold green]💵 Total Potential Savings: {analysis['total_potential_savings']}[/bold green]")
        console.print(f"[bold cyan]📈 Annual Savings Projection: {analysis['total_potential_savings'].replace('/month', '')} × 12 = ${int(analysis['total_potential_savings'].replace('$','').replace(',','').replace('/month','')) * 12:,}[/bold cyan]")
        console.print(f"\n[italic cyan]📊 {analysis['summary']}[/italic cyan]\n")
        
        # Save report
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = f"reports/cost_analysis_{timestamp}.json"
        
        report_data = {
            **analysis,
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "analysis_engine": "AI-Powered Cost Optimizer v2.0",
                "report_id": timestamp
            }
        }
        
        with open(report_file, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        console.print(f"[dim]📄 Full report saved to: {report_file}[/dim]\n")


def get_sample_infrastructure():
    """Sample AWS infrastructure data"""
    return {
        "account_info": {
            "account_id": "123456789012",
            "region": "us-east-1",
            "monthly_bill": "$8,500"
        },
        "compute": {
            "ec2_instances": [
                {
                    "type": "t3.2xlarge",
                    "count": 5,
                    "avg_cpu_usage": "15%",
                    "monthly_cost": "$1,198"
                },
                {
                    "type": "m5.xlarge", 
                    "count": 3,
                    "avg_cpu_usage": "45%",
                    "monthly_cost": "$414"
                }
            ]
        },
        "database": {
            "rds_instances": [
                {
                    "type": "db.r5.4xlarge",
                    "engine": "PostgreSQL",
                    "storage": "1TB",
                    "connections_per_day": "~50",
                    "monthly_cost": "$2,920"
                }
            ]
        },
        "storage": {
            "s3_buckets": [
                {
                    "name": "logs-archive",
                    "size": "500GB",
                    "storage_class": "Standard",
                    "access_frequency": "Once per month",
                    "monthly_cost": "$115"
                }
            ]
        },
        "networking": {
            "load_balancers": [
                {
                    "type": "Application LB",
                    "count": 4,
                    "monthly_cost": "$72"
                }
            ]
        },
        "waste_detected": {
            "unattached_ebs_volumes": {
                "count": 12,
                "size": "2.4TB",
                "monthly_cost": "$240"
            },
            "unused_elastic_ips": {
                "count": 3,
                "monthly_cost": "$11"
            },
            "old_snapshots": {
                "count": 45,
                "age": ">90 days",
                "size": "890GB",
                "monthly_cost": "$45"
            }
        }
    }


if __name__ == "__main__":
    """Main execution"""
    
    console.print("\n[bold]🚀 Starting AI Cost Optimization Analysis...[/bold]\n")
    
    # Initialize optimizer
    optimizer = CostOptimizer()
    
    # Get infrastructure data
    console.print("[cyan]📊 Loading infrastructure data...[/cyan]")
    infra_data = get_sample_infrastructure()
    
    console.print(f"[dim]Analyzing {len(infra_data)} categories of resources[/dim]\n")
    
    # Analyze with AI
    analysis = optimizer.analyze_infrastructure(infra_data)
    
    # Generate report
    optimizer.generate_report(analysis)
    
    console.print("[bold green]✅ Analysis complete![/bold green]")
    console.print("[dim]Check the reports/ folder for JSON output[/dim]\n")