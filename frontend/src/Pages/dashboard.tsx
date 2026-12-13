import { Link } from "react-router-dom"

interface BoxText {
	title: string,
	content: string,
	boxNr: string;
}

function Box({title, content, boxNr }: BoxText) { /* Basic InfoBox */
	return (
		<div id="box">
			<h2>{title}</h2>
			<p>{content}</p>
			<p>Box #{boxNr}</p>
		</div>
	)
}

export function Dashboard() {
 return ( /* Testing Elements */
    	<div>
			<nav>
				<ul>
					<li><Link to="/">Home</Link></li>
					<li><Link id="active" to="/Dashboard">Dashboard</Link></li>
                    <li><Link to="/Inventory">Inventory</Link></li>
					<li id="right"><a href="">Sign In</a></li>
					<li id="right"><a href="">Settings</a></li>
				</ul>
			</nav>
      		<h1>Dashboard</h1>
			<div className="container">
				<Box title="Orders In Progress" content="Hello!" boxNr="1"/>
				<Box title="Overdue Jobs" content="Hello!" boxNr="2" />
				<Box title="Daily Output" content="Hello!" boxNr="3"/>
				
			</div>
    	</div>
    )
}