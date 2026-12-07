interface BoxText {
	title: string,
	content: string;
}


function Box({title, content }: BoxText) {
	return (
		<div id="box">
			<h2>{title}</h2>
			<p>{content}</p>
		</div>
	)
}


function App() {
	return ( /* Testing Elements */
    	<div>
      		<h1>Dashboard</h1>
			<h2>Key Metrics</h2>
			<div className="container">
				<Box title="Productivity" content="Hello!" />
				<Box title="Current Stages" content="Hello!"/>
				<Box title="Inventory" content="Hello!"/>
			</div>
    	</div>
		
  	)
}

export default App
