function Box({title }: {title: string }) {
	return (
		<div id="box">
			<h2>{title}</h2>
		</div>
	)
}


function App() {
	return ( /* Testing Elements */
    	<div>
      		<h1>Dashboard</h1>
			<div className="container">
				<Box title="Hello World!" />
				<Box title="Test" />
				<Box title="Test2" />
				<Box title="Test3" />
			</div>
    	</div>
		
  	)
}

export default App
